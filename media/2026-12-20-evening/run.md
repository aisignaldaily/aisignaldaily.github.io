# We tested it No. 4 run (Sun Dec 20, 2026, ~6:24 PM CT)
Two fresh Claude helper agents (claude-opus, no tools, no other context), one prompt each, no edits. "Rolling Pepper Tacos" is a MADE-UP food truck, not a client (no bakery per Dec 15 rule).
Prompt run 1 (exact): "I run a taco food truck called Rolling Pepper Tacos. We sell birria tacos, quesadillas and horchata. Write me 7 Instagram posts for next week, one for each day (Monday to Sunday). For each one give a photo idea and the post text, ready to paste."
Prompt run 2: same + "Only use facts I give you. Mark anything else [CHECK]."
Full outputs: run1.txt, run2.txt (copied verbatim from the agents' replies).
## Our check, run 1 (facts the owner never gave)
- Its intro: "Anything in [brackets] is a detail only you know ... delete anything that isn't true."
- Mon FAIL: "Our birria tacos come with a cup of consommé" (a side the owner never listed)
- Tue FAIL: "No shortcuts, which is why it sometimes sells out. Come early"
- Wed PASS (soft description "full of cinnamon"; combo price bracketed)
- Thu FAIL: "Call or DM us ahead ... so your order is ready" (advance orders never mentioned)
- Fri PASS (gives open + closed versions)
- Sat FAIL: "Add birria meat and dip it in the consommé" (birria quesadilla option + consommé)
- Sun FAIL: "Birria tacos with consommé", "Quesadilla (birria inside or not?)"
Result run 1: 5 of 7 posts state facts the owner never gave; 0 invented prices/hours (bracketed).
## Run 2 (with the line)
0 of 7 posts with an unchecked fact. It even wrote: "I didn't describe your birria (slow-cooked, consomé, etc.) ... because you didn't give me those details."
Earlier runs (bakery, Dec 6 + Dec 13): 4 of 7 -> 1 of 7, 4 of 7 -> 0 of 7. Three nights total: 13 of 21 -> 1 of 21.
