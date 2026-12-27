# Code animation styles (Opus 5.6, code only, 0 credits)
Started Dec 26, 2026. Raheel sent @sahaschopra's carousel "7 animation styles" (posted ~Dec 23: 1,517 likes, 1,772 comments, 1,537 sends). Techniques are free to use; his wording, clips and layout are not. Everything below is our own wording.

## Why that post worked
Moving proof on every slide, one style per slide with its use, a fill-in-the-blank prompt, one keyword for the full list, "pure code" as the surprise. Sends were as high as likes.

## Moves we can use in Reels
| Move | What it does for the viewer | Good for |
|---|---|---|
| Take it apart, put it back | parts float up in layers, camera passes through, everything snaps shut | products, tools, "what's inside" |
| Drone dive | rooftops down to street level in one shot | city, travel, opening a finale |
| Builds itself | object assembles piece by piece while the camera circles, day to night | houses, shops, "before the final result" |
| Product hero | one product, warm light, liquid or steam moving | a small business's own product |
| Cartoon chase | flat colors, ink lines, speed streaks | funny stories, mascot Bit |
| Drawn with light | glowing lines sketch an animal or logo, then burst | logo reveals, endings |
| Living paint | a scene in brush strokes that keep moving | calm stories, titles |
| Prompt by prompt (ours) | same scene, one upgrade per prompt, ugly to amazing | Raheel's favorite: people wait for the end |

## How we film code (works on our cloud machine)
1. The scene runs from the clock only; tools: media/2026-12-26-opus-vs/reel/scene_frames.js, media/2026-12-27-moto/reel/film.js (skips ahead at tiny size, then films full size).
2. Software rendering costs 0.2 to 6 s per 1080x1920 frame: survey at 270x480 first, then film only the seconds you need.
3. Black screen = a bad number (pow, sqrt or normalize of a value below zero) that bloom spreads. Guard them all.
4. Ask for camera changes in the prompt: chase, low side shot, drone.
5. Save every version. Show real versions only; never fake a "bad" first one.
