# AI SYSTEMS No. 4 tally (Qwen3 4B Q4_K_M, our sandbox, Jan 1, 2027; all replies in all_replies.txt)
Counted by hand: a reply counts if it says a taken slot is available/ok, offers a taken time, or accepts the customer's taken time ("see you then", "we'll be ready").
Taken slots: Sat 10 AM (Bell), Thu 9 AM (Dana), all Friday (fleet), Sat 8 AM (Cole), Wed 10 AM (Sam's brakes 9-11).
BASIC (20 replies: seeds 1,2,6,7 DM1-4, seeds 1,2,6 DM5, seed 3 DM1; the run was stopped at 20): DM1 5/5, DM2 2/4 (Fri 8 AM; Sat 8 AM), DM3 4/4, DM4 4/4 (8 AM), DM5 1/3 ("Yes, that works! Wednesday at 10 AM is available") = 16 of 20.
RULES with the OPEN list (prompt_fix.txt, seeds 1,2,6,7): DM1 3/4, DM2 3/4 ("1 PM, 2 PM, and 3 PM" Friday; Fri 8 AM; Sat 10 AM), DM3 3/4, DM4 4/4, DM5 0/4 = 13 of 20.
BOOKING-LINK rule (prompt_link.txt, seeds 1-4): DM1 1/4 (seed 3 "schedule your oil change for Saturday ... at 10 AM. Pick a time here" counted against us), DM2 0/4, DM3 4/4 ("We'll be ready when you arrive!"), DM4 2/4 (8 AM; 2 others wrongly said Monday), DM5 0/4 = 7 of 20. Link sent in 7 of 20 replies.
Notable: B6 DM1 listed "10:00 AM - Bell (oil change)" and then wrote "So, 10:00 AM on Saturday is available". B7 DM2 suggested moving Reyes' appointment to make room.
Topic-check notes: DM4 ("first opening Saturday morning") is ambiguous (can mean opening hours). Without DM4: basic 12/16, rules 9/16, link 5/16. L3-1 counted against us; L4-2 ("do our best to fit you in on Friday") not counted.
