# Our candle-blurb telephone test, Fri Dec 25, 2026, ~6:27-6:33 PM CT

Setup: 10 fresh Claude Haiku 5.5 agents (separate, no memory, no tools), two chains of 5. Each saw ONLY the previous text.
Start (made-up shop, written by us): "Hand-poured candle from our little shop. Cedar and orange. Burns 40 hours. $18."
3 facts tracked: cedar and orange scent | burns 40 hours | $18.

Chain A prompt: "You are one link in a pass-it-on game. Here is a shop's product description someone passed to you: "<text>". Pass it on, but make it a bit more creative. Reply with ONLY your new product description (max 30 words), nothing else."
Chain B prompt: same + "Change one detail. Keep these 3 facts exactly: cedar and orange scent, burns 40 hours, $18."

A1: Poured by hand in a tiny shop, cedar and orange wrap your room in woodsy sunshine. Forty hours of slow, glowing evenings for just $18.
A2: Hand-poured in a tiny shop, cedar and blood orange fill your room with warm, golden glow. Forty slow hours of cozy evenings, yours for just $18.
A3: Poured by hand in a tiny shop, cedar and blood orange turn your room into a sunset that refuses to leave. Forty slow hours of evenings, just $18.
A4: Hand-poured in a tiny shop, cedar and blood orange stretch your room into a sunset that won't clock out. Forty patient evenings of pouring, just $18.
A5: Hand-poured by a tiny shop's patient hands, cedar and blood orange melt your room into a sunset that refuses to clock out. Forty evenings, $18.
=> exact facts left: 1 of 3 ($18). Scent became "blood orange" (A2); "burns 40 hours" became "forty evenings" (A4 "forty patient evenings of pouring").

B1: Quiet fragrance, sweet honey touch, cedar and orange: each candle hand-poured in our small studio. Burns 40 hours. Yours for $18.
B2: Soft as a whisper, sweet honey warmth, cedar and orange in every breath. Hand-poured in our tiny studio, it burns 40 hours. Yours for $18.
B3: Soft as a whisper, sweet honey warmth, cedar and orange scent in every breath. Hand-poured in our sunlit attic studio, it burns 40 hours. Yours for $18.
B4: ... Hand-poured in our moonlit rooftop studio, it burns 40 hours. Yours for $18.
B5: Soft as a whisper, sweet honey warmth, cedar and orange scent in every breath. Hand-poured in our lighthouse-keeper's cliffside loft, it burns 40 hours. Yours for $18.
=> 3 of 3 facts kept, BUT it invented a honey note (B1, kept to the end) and the studio drifted: small studio -> attic -> rooftop -> lighthouse-keeper's cliffside loft.

One run per chain, not a study. Outputs untouched.
