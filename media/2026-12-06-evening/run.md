# Builder lessons No. 3 test run (Sun Dec 6, 2026, ~6:23 PM CT)
Model: Claude (fresh agent, no tools, no other context), one prompt, no edits.
Prompt (exact):
"I run a small neighborhood bakery called Sunny Side Bakery. We make sourdough, croissants and cinnamon rolls. Write me 7 Google Business Profile posts for next week, one for each day (Monday to Sunday). For each one give a photo idea and the post text, ready to paste."
(Sunny Side Bakery is a made-up test bakery, not a real client.)

## Our check (4 rules: only facts the owner gave / no invented prices or hours / one clear ask / local angle)
- Prices: 0 invented. Hours: 0 invented. It left 9 [brackets] for the owner instead (time x3, days and times, cutoff date, Sat hours, Sun hours, pre-order details, time-from-dough).
- Mon FAIL: "we sell out most days" + "our own starter ... long, slow rise" (owner never said)
- Tue FAIL: "every one is shaped by hand right here in our kitchen" (owner never said)
- Wed PASS (descriptive only; clear ask)
- Thu FAIL: "our holiday slots fill up fast" + assumes they take holiday orders (owner never said)
- Fri FAIL: "cinnamon rolls and croissants usually go first" (owner never said)
- Sat PASS (general reheating tip, clear ask)
- Sun PASS (asks for a Google review), minor: "we read every single one" is a promise only the owner can make
- Local angle: 0 of 7 name the street, town or a local event ("neighborhood" only).
Result: 3 of 7 passed as-is; 4 of 7 stated facts the owner never gave (mostly fake "busy" claims: sell out, fill up fast, go first); 0 fake prices or hours.

## Run 2: the one-line fix (same prompt + "Only use facts I give you. Mark anything else [CHECK].") ~6:40 PM CT
Fresh Claude agent, no tools, no edits. Result: 13 [CHECK] marks (hours, prices, how to order, coffee, sell-outs, behind-the-scenes detail).
- Made-up facts: 1 of 7 posts (Thu: "Sunny Side Bakery takes advance orders for sourdough, croissants and cinnamon rolls" stated as fact; only HOW to order was marked [CHECK]).
- Mon, Tue, Wed, Fri, Sat, Sun: no claim beyond the owner's facts (Tue "one of the things we're proudest of" is opinion; Sat "come early for the best pick [CHECK: only if things really do sell out]").
Result: posts with made-up facts 4 -> 1. It also said it left out "fresh daily", "made from scratch", "best in town" on purpose.
