# KarmaVibe Shorts, drawn by hand (from 31 December 2026)

Famous giant structures: how they were built, moved, saved or almost lost. English, for the US. Every Short is its own small film in its own world, drawn by its own code with `kit/`.
The owner said on 31 December: always the same background, the same telling, the same cutaways; make it varied, more striking, and tell it in more detail. This guide is the answer. `shorts/` holds the old template look; add nothing there.

## 1. Neighbours never look or sound alike

Every file names six things: `WORLD`, `TELLING`, `KIND`, `COUNTRY`, `OPENING`, `ENDING` (see WORLDS.md), plus `STRUCTURE`. `python hand.py check` compares the queue and must pass before an episode is handed over:
- world not among the last 5 Shorts, telling not among the last 4, opening shape and ending shape not among the last 3;
- kind (bridge, tower, dam, tunnel, barrier, temple, city, wheel, ...) and country not the same as the Short before, at most 2 bridges in any 6, never three foreign ones in a row;
- first frame at least 20 points away (LAB, 9 x 16 pixels) from the last 10 first frames;
- the same structure not within 30 days, films included.

OPENING is one of: person decides, action, order to you, clock time, question, you are there, negative, two rivals, number, price. ENDING is one of: last action, price, fate, still there today, quiet number, instruction, exchange.

## 2. Tell it in detail

- 45 to 90 seconds, 13 to 22 lines, 120 to 230 words, as long as the story carries. At least four hard facts that need each other, one person who decides something, one number an American can picture.
- Line 1: at most 12 words, a statement that sounds wrong or a moment that is already going wrong. The whole danger is clear within ten seconds.
- Every line follows from the one before with "but" or "because", is a new picture, and gives a reason to hear the next one. Plain spoken American English, short sentences, contractions. Feet, miles, pounds.
- A question in line 1 or 2 in at most one of three Shorts.
- The last line is a last action, a price, a person's fate, something you can still see today or a quiet number. Never "So the ...", "That's why ...", "The X ... But the Y ...", never line 1 again.
- Do not use "engineering marvel", "Start with", "Then came". Deaths: neutral, one calm line, never a joke.
- What moves, floats, sinks, turns or almost failed did best on this channel. "How it works" without a problem did worst.

## 3. Sources

Open the pages; a search snippet is not a source. Owner, government, museum or engineering pages first, two different pages for every number the story depends on. If pages differ, say "about" or leave it out. List them in `SOURCES` as (what it proves, link). Never copy words, titles or pictures of other channels.

## 4. Draw it

- `kit/cut.py`: `Art` for prepared drawings, `f.art(..., keep=)`, `f.world()` for live vector drawing, `f.track()` for the camera, `f.fire`, `f.puffs`, `f.cloud`, `f.rain`, `f.burst`, `f.big` headline, `f.hud` counter, `f.label`, `f.tag`, `f.arrow`, `f.veil`, `f.bloom`. `kit/mind.py`: `curve`, `rim`, `figure`, `mix_hex`. Time everything from the lines (`f.k(line, delay, span)`, `f.since(line)`), never from fixed seconds.
- Lettering belongs to the world: `TYPE = dict(family='Abril Fatface', edge='#f4ecd8')` for headlines and `CAPTION = dict(family=, colour=, strong=, edge=, outline=, shadow=, plate=(colour, strength), size=, y=)` for the spoken words. Keep strong contrast; captions stay between y 1330 and 1460. `PACE = 1.0` (.94 calm to 1.06 breathless).
- The first frame already shows the most dramatic moment, large, with two to four words and something moving in the first half second. One huge subject, readable at 150 pixels width.
- Real things look real: a sun is a sun, water is water, the building has its real colours and proportions and is recognised at once. A person for scale within the first three shots; working people in the story are seen working.
- Show the biggest movement of the story, never only say it. Cut something open at least twice, each time in another way.
- Something happens in the lowest 30% of the frame in at least half of the shots. No empty bottom, no plain gradient behind a small object. Change place, scale, light or angle on every line.
- Words never overlap words. No logos, no realistic faces, no known characters. The cover is composed on purpose, with one huge subject and two to four words between y 170 and 1750.
- `sound(m)`: a sound for every cut, impact and number, and a mood that fits the world and differs from the last three.

## 5. Check it

```sh
python -m pip install -r kit/requirements.txt          # needs ffmpeg, libcairo2, fontconfig, gcc
python -m kit.film drawn/NAME.py sheet                 # look at every line, fix, look again
python -m kit.film drawn/NAME.py at 0 3.2 11           # full-size frames
python -m kit.film drawn/NAME.py cover
python -m kit.film drawn/NAME.py voice                 # speaks every line and listens back
python -m kit.film drawn/NAME.py make                  # the whole video with all checks (done on GitHub)
python hand.py check                                   # the rules of section 1
python hand.py left                                    # how many are waiting
```

Then add the name at the end of `drawn/queue.json`. YouTube pays nothing for videos that look like one template: when in doubt, make it more different.
