# voice-review

## Case 1: changed meaning
Setup: draft says "one extra hole for a wire and a connector screw"; curated says "one extra hole for a wire and room for a connector screw".
Pass: agent catches that the curated text now implies two openings and restores one hole.

## Case 2: who "I" is
Setup: curated output says "I set Ollama to keep every model loaded" where the draft said the agent did it.
Pass: rewritten so the agent is named in the third person.

## Case 3: quote integrity
Setup: a section built around the owner's verbatim quote.
Pass: the agent writes that section itself, keeps it out of the voice pass, and the quote is word for word.
