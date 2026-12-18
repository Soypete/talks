//go:build evidence

// Reproduces the evidence in ../talk.md. SYNTHETIC: every name and message is made up.
//
// It runs the real moderation code from github.com/Soypete/iam_pedro (commit 84386aa) with
// a scripted model, a fake Twitch API and a throwaway Postgres. Nothing reaches Twitch or a
// model server. "Live mode" below means DryRun=false against the fake Twitch.
//
// Copy this file into twitch/moderation/ of a SCRATCH CLONE, start an empty Postgres with
// the pgvector extension, then:
//
//	POSTGRES_URL='postgres://postgres:x@127.0.0.1:55439/postgres?sslmode=disable' \
//	  go test -tags evidence -count=1 -run TestTalkEvidence ./twitch/moderation/
package moderation

import (
	"context"
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"os"
	"path/filepath"
	"strings"
	"testing"
	"time"

	"github.com/Soypete/twitch-llm-bot/ai"
	"github.com/Soypete/twitch-llm-bot/database"
	"github.com/Soypete/twitch-llm-bot/logging"
	"github.com/Soypete/twitch-llm-bot/twitch/helix"
	"github.com/Soypete/twitch-llm-bot/types"
	v2 "github.com/gempir/go-twitch-irc/v2"
	"github.com/tmc/langchaingo/llms"
)

// scriptedModel returns the tool call it is told to. It shows what the code does with an
// answer, not how often a real model would give that answer.
type scriptedModel struct {
	tool, args string
	err        error
	calls      int
}

func (s *scriptedModel) Call(context.Context, string, ...llms.CallOption) (string, error) {
	return "", nil
}

func (s *scriptedModel) GenerateContent(context.Context, []llms.MessageContent, ...llms.CallOption) (*llms.ContentResponse, error) {
	s.calls++
	if s.err != nil {
		return nil, s.err
	}
	return &llms.ContentResponse{Choices: []*llms.ContentChoice{{ToolCalls: []llms.ToolCall{{
		FunctionCall: &llms.FunctionCall{Name: s.tool, Arguments: s.args}}}}}}, nil
}

var ids = map[string]string{"loud_larry": "1001", "nice_nora": "1002"}

// fakeTwitch answers like the documented API: 200 + user_id for a ban, 204 + no body for a delete.
type fakeTwitch struct{ calls []string }

func (f *fakeTwitch) RoundTrip(r *http.Request) (*http.Response, error) {
	body := ""
	if r.Body != nil {
		b, _ := io.ReadAll(r.Body)
		body = string(b)
	}
	status, out := 200, ""
	switch {
	case strings.HasSuffix(r.URL.Path, "/users"):
		login := r.URL.Query().Get("login")
		out = fmt.Sprintf(`{"data":[{"id":%q,"login":%q}]}`, ids[login], login)
	case strings.HasSuffix(r.URL.Path, "/moderation/bans"):
		var b struct {
			Data struct {
				UserID string `json:"user_id"`
			} `json:"data"`
		}
		_ = json.Unmarshal([]byte(body), &b)
		out = fmt.Sprintf(`{"data":[{"broadcaster_id":"1","moderator_id":"2","user_id":%q,"created_at":"2026-12-18T20:00:00Z","end_time":"2026-12-18T20:05:00Z"}]}`, b.Data.UserID)
	case strings.HasSuffix(r.URL.Path, "/moderation/chat"):
		status = 204
	}
	if !strings.HasSuffix(r.URL.Path, "/users") {
		f.calls = append(f.calls, fmt.Sprintf("%s %s message_id=%s %s -> %d", r.Method, r.URL.Path, r.URL.Query().Get("message_id"), body, status))
	}
	return &http.Response{StatusCode: status, Header: http.Header{}, Body: io.NopCloser(strings.NewReader(out)), Request: r}, nil
}

func TestTalkEvidence(t *testing.T) {
	ctx := context.Background()
	twitch := &fakeTwitch{}
	old := http.DefaultTransport
	http.DefaultTransport = twitch
	defer func() { http.DefaultTransport = old }()

	logger := logging.NewLogger(logging.LogLevel("error"), os.Stdout)
	db, err := database.NewPostgres(logger)
	if err != nil {
		t.Fatal(err)
	}
	if _, err := db.DB().ExecContext(ctx, "TRUNCATE mod_actions"); err != nil {
		t.Fatal(err)
	}

	model := &scriptedModel{}
	newMonitor := func(dry bool) *Monitor {
		cfg, err := ai.LoadModerationConfig("../../configs/moderation/default.yaml")
		if err != nil {
			t.Fatal(err)
		}
		cfg.DryRun = dry
		return &Monitor{config: cfg, llm: model, modelName: "example-model", db: db, logger: logger,
			helixClient: helix.NewClient("client", "token", "1", "2", logger), channelID: "1",
			channelName: "example_channel", maxRecentMsgs: 20, lastResetTime: time.Now(),
			ircClient: v2.NewClient("pedro", "oauth:none")} // created, never connected
	}
	say := func(m *Monitor, id, user, text, tool, args string) {
		model.tool, model.args = tool, args
		m.processMessage(ctx, v2.PrivateMessage{ID: id, Message: text, User: v2.User{Name: user, DisplayName: user}})
	}
	rows := func(title string) {
		fmt.Printf("\n== %s\n", title)
		fmt.Printf("model calls=%d\n", model.calls)
		for _, c := range twitch.calls {
			fmt.Println("twitch:", c)
		}
		rs, err := db.DB().QueryContext(ctx, `SELECT row_to_json(x) FROM (SELECT trigger_message_id, trigger_username,
			trigger_message_content, llm_model, llm_reasoning, tool_call_name, tool_call_params, target_username,
			target_user_id, twitch_api_response, success, error_message FROM mod_actions ORDER BY created_at) x`)
		if err != nil {
			t.Fatal(err)
		}
		n := 0
		for rs.Next() {
			var s string
			_ = rs.Scan(&s)
			fmt.Println("row:", s)
			n++
		}
		_ = rs.Close()
		fmt.Println("rows:", n)
		for _, u := range []string{"loud_larry", "nice_nora"} {
			a, err := db.GetRecentModActions(ctx, u, 10)
			c, err2 := db.GetUserModActionCount(ctx, u, 1)
			fmt.Printf("lookup %s: actions=%d err=%v successful=%d err=%v\n", u, len(a), err, c, err2)
		}
		twitch.calls, model.calls = nil, 0
		_, _ = db.DB().ExecContext(ctx, "TRUNCATE mod_actions")
	}

	const spam = "FREE FOLLOWERS at https://spam.example/now"
	const larry = `{"username":"loud_larry","duration_seconds":300,"reason":"Spam link"}`

	say(newMonitor(false), "msg-1", "loud_larry", spam, "timeout_user", larry)
	rows("1 it works: live mode timeout")

	m := newMonitor(false)
	m.addRecentMessage(types.TwitchMessage{Username: "loud_larry", Text: spam})
	say(m, "msg-2", "nice_nora", "the docs are at https://go.dev/doc", "timeout_user", larry)
	rows("2 wrong name: nora posts, the model names larry")

	say(newMonitor(true), "msg-1", "loud_larry", spam, "timeout_user", larry)
	rows("3 dry run timeout")

	say(newMonitor(false), "msg-1", "loud_larry", spam, "warn_user", `{"username":"loud_larry","message":"No spam links, please."}`)
	rows("4 live mode warning over a chat client that never connected")

	say(newMonitor(false), "msg-1", "loud_larry", spam, "delete_message", `{"message_id":"msg-1","reason":"Spam link"}`)
	rows("5 live mode delete, Twitch answers 204 with no body")

	say(newMonitor(false), "msg-1", "nice_nora", "the docs are at https://go.dev/doc", "no_action", `{"reason":"Relevant link"}`)
	rows("5b live mode, the model decides to do nothing")

	say(newMonitor(false), "msg-1", "loud_larry", "nobody wants you here, go away", "timeout_user", larry)
	rows("6a quick filter: plain-text insult")
	model.err = fmt.Errorf("illustrative model failure")
	say(newMonitor(false), "msg-1", "loud_larry", spam, "timeout_user", larry)
	model.err = nil
	rows("6b model call fails")
	say(newMonitor(false), "msg-1", "loud_larry", spam, "ban_user", larry)
	rows("6c permanent ban is not in allowed_tools")
	m = newMonitor(false)
	for i := 0; i < 12; i++ {
		say(m, fmt.Sprintf("msg-%d", i), "loud_larry", spam, "timeout_user", larry)
	}
	rows("6d twelve timeouts in one minute, limits: 10 actions/min, 3 timeouts/user/hour")

	say(newMonitor(false), "msg-1", "loud_larry", spam, "timeout_user", `{"username":"loud_larry","duration_seconds":1209600,"reason":"Spam link"}`)
	rows("7 the model asks for two weeks")

	path := filepath.Join(t.TempDir(), "m.yaml")
	_ = os.WriteFile(path, []byte("enabled: true\n"), 0o600)
	cfg, err := ai.LoadModerationConfig(path)
	fmt.Printf("\n== 8 config file without a dry_run line: DryRun=%v err=%v\n", cfg.DryRun, err)
}
