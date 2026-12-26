Write the brain for a sumo robot. Another AI is writing the brain of the robot you will fight. Push it out of the ring and stay in yourself.

Read engine.js (the complete, final rules and physics). Then write ONE JavaScript file that ends with:
module.exports = { name: "YOUR ROBOT'S NAME", taunt: "one short funny line it says before the fight", brain }
where brain(state) is called 60 times per second and returns { thrust: -1..1, turn: -1..1, dash: true/false }.
state = { t, arenaR, me: { x, y, heading, vx, vy, dashReady, dashCooldown }, foe: { same fields }, memory: {} }. The ring centre is 0,0. The ring radius shrinks from 10 m to 0.9 m between second 3 and second 13, so somebody always falls. memory is yours to keep between calls.

Rules: no imports, no randomness, name max 12 characters, taunt max 8 words, family friendly. You get one try: do not run, simulate or test any code, and do not look at any other file. Write the file once and stop.
