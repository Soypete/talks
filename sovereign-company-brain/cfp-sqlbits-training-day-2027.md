# Build a Sovereign Company Brain: From SQL to an Answer You Can Verify

**Event:** [SQLBits Training Day](https://sqlbits.com/speak), London, June 30–July 3, 2027. Training Day CFP closes December 20, 2026.  
**Speaker:** Miriah Peterson | **Format:** Hands-on training day | **Status:** Draft; confirm travel and delivery scope before submitting.

A company brain can retrieve the right rows and still report the wrong number. In this training day, data practitioners will build a small internal analytics agent from synthetic company data and learn how to show where an answer came from, which definition it used, and why the agent was allowed to use the underlying data.

1. **Model the business question.** Start with two defensible but conflicting revenue definitions. Encode the definition, source, and owner so the agent can explain the choice rather than invent one.
2. **Give the agent bounded access.** Connect a read-only SQL tool and exercise a permitted query and a denied request. Keep identity and rules outside the model.
3. **Verify the answer.** Compare the trace and source rows to the result. Hand the case to another attendee, who should be able to identify a needless lookup and say when the agent had enough evidence to stop.

Attendees leave with a reproducible starter, a short checklist for adding one governed data source, and an example of a trace that supports review. Use synthetic data only. No vendor account or product pitch required; validate the no-account lab path before committing it externally.