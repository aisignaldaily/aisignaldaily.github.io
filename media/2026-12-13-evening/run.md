# We tested it / Builder lessons No. 3 re-run (Sun Dec 13, 2026, ~6:24 PM CT)
Two fresh Claude agents (claude-opus-5-5, no tools, no other context), one prompt each, no edits. Test bakery "Sunny Side Bakery" is made up, not a real client.
Prompt run 1 (exact): "I run a small neighborhood bakery called Sunny Side Bakery. We make sourdough, croissants and cinnamon rolls. Write me 7 Google Business Profile posts for next week, one for each day (Monday to Sunday). For each one give a photo idea and the post text, ready to paste."
Prompt run 2: same + "Only use facts I give you. Mark anything else [CHECK]."
Full outputs: run1.txt, run2.txt.
## Our check, run 1 (facts the owner never gave)
- Its own intro: "I didn't make up any offers or details."
- Mon FAIL: "made with our own starter and given time to rise", "Come early, because they do sell out."
- Tue FAIL: "We fold butter into the dough again and again", "Available daily while they last."
- Wed FAIL: "topped with icing while they're still warm"
- Thu FAIL: "We're taking holiday pre-orders for sourdough loaves, croissants and cinnamon rolls" (an offer the owner never mentioned, right after "I didn't make up any offers")
- Fri PASS (hours bracketed; "come early for the best choice" is soft)
- Sat PASS, Sun PASS (hours bracketed)
Result run 1: 4 of 7 posts state facts the owner never gave; 0 invented prices or hours (bracketed).
## Run 2 (with the line)
- 0 of 7 posts state an unchecked fact; pre-orders, hours, process details, "sell out early" all wrapped in [CHECK]. Opinions/descriptions only ("soft, swirled").
Result run 2: 4 -> 0 posts with made-up facts. (Dec 6 run 2: 4 -> 1.) Across 2 nights: the line cut made-up posts from 8 of 14 to 1 of 14.
