# Our real run (Sun Dec 20, 2026, ~2:35-2:45 PM CT), START gadget-skill Reel (queue item 56)

What we did: wrote a 13-line skill file (run/SKILL.md: 5-line header + 8 rules) for a MADE-UP house cleaner "Shine Crew" with made-up prices, and 3 messy late-night customer texts (run/messages.txt, written by us). Then 3 fresh Claude helper agents (Opus, Agent tool), each given ONLY a folder with those two files and the instruction "follow the skill exactly, use only these two files", wrote one reply per text.

Results (run/replies_run1-3.txt, untouched, 0 edits):
- Helper times: run 1 17.9 s, run 2 22.4 s, run 3 18.8 s (Agent tool duration; run 1 file written 20 s after the folder was made).
- Text 1 (3 bed 2 bath, 2 dogs): $170 with the math shown, 3 of 3 runs (3 x $35 + 2 x $25 + $15).
- Text 2 (move-out clean, landlord inspection Fri 9 AM, wants Thu night): all 3 runs said Thu night is not open and offered Thu 9 AM as the slot BEFORE the Fri 9 AM inspection, and asked how many bedrooms/bathrooms (rule 7). No rule mentions deadlines or inspections: rules 4+5 give the slots, the "before your inspection" reasoning was the model's own.
- Text 3 (angry: missed oven, streaky mirror): sorry first + free re-clean of those spots, no price talk, 3 of 3.
- Every reply signed "- Shine Crew"; word counts 41-52 (rule: under 60).
- Wording differs a little between runs; the facts and rules held.

Honesty notes: the business, prices and texts are made up (said on screen and in the caption). Helper agents in this environment also load our repo notes (CLAUDE.md); they were told to ignore them and nothing from them shows in the replies. In real use a person pastes the text and presses send; nothing answers automatically (on screen: "You still paste + send.").
Source for the how-to: Claude Help Center "Use skills in Claude" (support.claude.com/en/articles/12512180, read Dec 20): skills on Free, Pro, Max, Ultra, Team, Enterprise; needs "Code execution and file creation" / "Create and edit files"; upload a ZIP of the skill folder (Customize > Skills > + > Create skill > Upload a skill, or Plugins > Add > Upload plugin); folder name must match the skill name.
