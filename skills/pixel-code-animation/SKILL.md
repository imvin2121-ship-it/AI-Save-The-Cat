---
name: pixel-code-animation
description: Make pixel animation for the creator's pixel MVs with code instead of video generation quota. AI generates sprite strips and background plates once, then code owns timing, parallax, camera, particles and rendering. Use for walking, driving, weather, lights, transitions, lyric-timed movement and any repeatable motion. Borrowed from OpenAI Game Studio sprite-pipeline and imagegen, merged with the creator's pixel MV rules.
---

# Pixel Code Animation

## Core idea

- Split the shot into assets and motion. AI image generation makes the assets once. Code animates them forever at zero video quota.
- Never draw characters from code rectangles. That is the primitive look the creator already rejected from GPT code animation. Character quality comes from a generated sprite, code only moves it.
- Code-drawn backgrounds are flat. Prefer a generated background plate, or split a generated first frame into sky, far, mid and foreground layers for parallax. Code-drawn hills and trees are a fallback for tests and silhouettes.

## Asset generation, from imagegen and sprite-pipeline

- Start from the approved character sheet. It is canonical for face, costume and palette. Never rewrite clothes from script text.
- Generate the whole animation strip in one edit request, never frame by frame. Frame-by-frame generation drifts in face, scale and costume.
- Label the input image by role in the prompt. The sheet is identity and costume reference, not the pose to copy.
- State invariants every time. Same character, same facing, same palette, same proportions, same baseline, exact frame count, equal slots, no scenery, no text, no labels.
- Ask for a flat solid magenta #FF00FF background when transparency is unavailable. Chroma-key it in code and despill the fringe.
- Change only the pose between frames. Repeat the invariants on every iteration and make one targeted change at a time.
- Inspect the strip before animating. Check frame count, feet not cropped, no duplicate limbs, costume unchanged.

## Normalization

- Split the strip into equal slots, key out the background, trim each frame.
- Use one shared scale from the tallest frame. Per-frame scaling makes the character pulse.
- Anchor every frame bottom-center on a fixed canvas so feet stay on one baseline.
- Quantize alpha after resizing so edges stay hard. Render on a small logical canvas such as 312x176 and upscale with nearest neighbour to 1248x704. Never smooth-scale pixel art.

## Code animation

- Build the scene as layers with different scroll speeds. Sky and moon fixed, far hills slow, mid ground medium, foreground grass fast. Parallax sells movement while the character stays in frame.
- Drive everything from one timeline in seconds. Walk cycle frame, bob, background scroll, particles and camera all read the same t, so a shot can be re-timed to a lyric line exactly.
- Run sprite cycles at 8fps inside a 12fps render for the pixel MV feel. Keep camera moves small and slow, or locked. No push-in unless the creator asks.
- Add life with cheap code effects. Twinkling stars, fireflies, rain, snow, window light flicker, water shimmer, dust, headlight glow, STOP sign passing, subtitle-safe negative space.
- Ease entrances and exits. Linear motion reads as a game demo, eased motion reads as film.

## What code should own, what AI video should keep

- Code owns walking, running, driving, cycling, parallax travel, weather, day to night, lights turning on, camera pans across a plate, title and lyric typography, transitions, loops and any shot that must hit an exact beat.
- AI video keeps close emotion, dancing, embracing, hand acting, hair and cloth performance, and any shot where the face must change expression over time.
- A hybrid film is the cost saver. Code shots fill travel, atmosphere and transitions at zero quota. The daily video budget goes only to performance shots.

## Render and verify

- Render frames with Python and Pillow, encode with ffmpeg, always pass -nostdin. Deliver 1248x704, 12fps, exact duration, no audio, plus a GIF preview for the phone.
- Extract a contact sheet of at least four moments and read it before delivering. Check baseline, scale drift, magenta fringe, duplicate people and subtitle space.
- Keep the render script and raw strip in the project folder. Re-rendering a fix must cost seconds, not a generation.

## Worked example

- 2026-12-13 prototype in the project folder. One generated 8-frame walk strip of the character lead from an approved sheet, chroma-keyed and normalized, walking through code parallax hills, pines, a lit cabin, moon, stars and fireflies. Six seconds at 12fps rendered locally, zero video quota used.
- Honest limit of that prototype. The character reads well, the code-drawn background is simple. The production upgrade is a generated background plate split into parallax layers, not more code drawing.
- V2 upgrade same day at the creator's request. AI generated a far background plate (sky, moon, misty mountains) and a separate foreground strip on magenta (rolling hill, dirt path, pines) using the plate as palette reference. Code chroma-keyed the strip, eroded alpha to kill magenta fringe, mirror-tiled both layers for seamless wrap, scrolled far layer at 7px/s and foreground at 46px/s, character walking on the path with fireflies. Result reads as a painted pixel film frame, not a code demo. Assets in assets/, script render_v2.py.