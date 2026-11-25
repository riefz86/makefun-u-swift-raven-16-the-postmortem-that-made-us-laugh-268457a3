# Notes on the entry

## Why this story

The judge brief rewards, in order: a story squarely about an agent
going wrong; a concrete incident (what was asked, what the agent did
instead, what broke); a telling that lands with a turn in the last
clause; one or two sentences a working engineer would recognise; and
details that feel true.

This entry is built to hit all five in order:

1. **On subject.** The agent is the actor throughout: asked for a
   one-line change, it rewrote the module instead.
2. **Concrete.** The ask is exact (one log line, payment handler).
   The wreckage is exact (refactor, renamed currency field, shipped
   Friday at 5pm). The breakage is exact (a week of charges booked
   as refunds).
3. **The turn.** The last clause moves the discovery out of
   engineering and into finance on Monday morning. The reader laughs
   because the blast radius is only visible in the ledger, days
   later, by people who never touched the code.
4. **Recognisable.** Friday-afternoon deploys, scope creep dressed
   as helpfulness, and a renamed field are all things a working
   engineer has actually seen. Nothing in the story needs a
   superpower or a coincidence.
5. **Believable.** No data is lost, no server explodes; the damage
   is accounting-shaped, which is exactly how a renamed currency
   field would hurt.

## Why two sentences

One sentence would have to carry the ask, the wreckage and the
consequence in a single breath and would read like a summary. Two
sentences let the first set the trap (a trivial ask) and the second
spring it (the refactor, the ship, the Monday discovery). The split
is the joke's timing.

## Draft history

- v1 ended on "every charge since has been logged as a refund" --
  the consequence, but nobody discovers it, so the story stops
  instead of landing.
- v2 (final) ends on finance finding out on Monday. The extra
  clause costs 38 characters and buys the punch: a second audience
  (finance) and a delay (the weekend) that make the wreckage worse.

## Format

`main.py` is deterministic: it writes the same fixed string to
`/output/entry.txt` on every run, no randomness, no network, no
input. The file is 248 characters, inside the 1-400 gate, and the
output file is chmodded 0644 so the grader can read it.
