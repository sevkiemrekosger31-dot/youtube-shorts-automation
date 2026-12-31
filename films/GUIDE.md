# KarmaVibe long films (from January 2027)

One film every 3 days, 6 to 9 minutes, English, for the US: a famous giant structure and the moment it almost went wrong. The owner said on 31 December 2026: always the same background, the same telling, the same cutaways; everything must become more varied and more striking, and told in more detail. So every film is drawn in its own world with `kit/`. The older films (`burj_khalifa`, `three_gorges`, `hong_kong_macao_bridge`, `panama_canal`, `golden_gate`, `hoover_dam`, `shanghai_tower`) use another engine; their guide is `GUIDE-old-look.md`. Make nothing new in that look.

## Files

- `films/<slug>/film.py` : everything. Slug with underscores, `ID` = slug.
- `films/<slug>/meta.py` : two lines: `from drawnfilm import of` and `META = of(__file__)`.
- More drawing files beside it if needed (`from films.<slug>.parts import ...`).
- The name goes into `films/queue.json`.

`film.py` has `ID`, `TITLE`, `ABOUT`, `TAGS`, `SOURCES` (what it proves, link), `STRUCTURE` (the plain name, for the 30-day rule), `WORLD`, `KIND`, `COUNTRY`, `CHAPTERS` (line index: name, the first index is 0), `LINES`, optionally `TYPE`, `CAPTION`, `PACE`, and `draw(f)`, `cover(f)`, `sound(m)`. The picture is 1920 x 1080. Read `kit/cut.py`, `kit/mind.py`, `kit/sound.py`, `kit/film.py`, `drawn/GUIDE.md`, `drawn/WORLDS.md` and two finished episodes in `drawn/` first.

## Nothing repeats

- A structure that was shown as a Short or a film in the last 30 days is not free (`python3 films/common/assets.py free` lists the waiting films that are). One structure, one film, for ever. A film never retells a Short: another question, other pictures.
- Every film has its own `WORLD` (not one of the last 3 films), its own colours, light, texture, lettering, music mood, its own way of telling (`drawn/WORLDS.md`, ten tellings), its own first picture and its own ending. Neighbours differ in kind and country.
- No list of questions at the beginning, no "Today, we're slicing", no "So what should we cut open next?" at the end.

## Tell it

- 110 to 170 lines, one idea per line, spoken by a friend who knows the story: contractions, short sentences, concrete verbs, feet, miles, pounds.
- 0 to 3 seconds: the most dangerous moment, already moving, one sentence of at most 12 words. 3 to 10: what is at stake, one number. 10 to 20: who tried first and failed. 20 to 30: the first action of the story. The title may stand over the picture for two seconds.
- Then the real order: why it seemed impossible, the ground, the work step by step, the mistake or turn nobody expects, the finish, what it cost in money and lives (neutral, attributed), what you can still see today.
- A new problem or a turn at least every 45 seconds. Every step solves one problem and brings up the next. Explain a technical word at once by what it does. People decide things: name the engineers and what they had to choose.
- 7 to 11 chapters of at least 20 seconds, with names that make curious.
- Every number, date and name needs a source page that you opened, at least eight pages: owner, government, engineering journals, museums first. If sources differ, say "about". Leave out what you cannot confirm.
- `ABOUT`: 3 to 5 sentences for people and for search, with the name of the structure in the first one, and a note that drawings are simplified.

- Taken by his other channels: Mount Rushmore, Titanic, Hindenburg, Saturn V, Alcatraz, Great Pyramid, Colosseum, Stonehenge, Machu Picchu, the Great Wall, Chernobyl, D.B. Cooper, the Winchester House, Derinkuyu, Coral Castle, the Loretto staircase.

## Draw it

- The structure is recognised at first glance, in its real colours and proportions, and is cut open at least four times, each time in another way (a slice, a peeled skin, a lifted roof, an X-ray strip, a shaft, a drawer).
- Change place, scale, light or angle on every line. Fill the frame, also its edges and its lowest third. Something moves all the time.
- Show the biggest movement of the story. People at work for scale. Real things look real.
- Words never overlap words. Captions sit at y 930 to 1040: keep that strip free. No logos, no realistic faces, no text in pictures except labels.
- The cover decides whether anybody clicks: one picture that raises a question, at most three words that do not repeat the title, a layout unlike the last three covers. Look at it at 240 pixels width. Keep the lower right corner free of words (YouTube puts the length there).

## Check it

```sh
python -m pip install -r films/requirements.txt        # needs ffmpeg, libcairo2, fontconfig, gcc
python -m kit.film films/<slug>/film.py sheet          # look at every picture, fix, look again
python -m kit.film films/<slug>/film.py at 0 30 122    # full-size frames
python -m kit.film films/<slug>/film.py cover
python -m kit.film films/<slug>/film.py voice          # every line is spoken and heard back, free
python films/common/test_films.py
```

The whole film is made and checked on GitHub when a branch `new-episodes-film-<slug>` is pushed. No step costs money.

## Next films (free of the 30-day rule on 31 December 2026, all numbers still to be checked)

1. **Kansai Airport, Japan**: an airport on an island they poured into the sea has been sinking since the day it was built, and they planned for it (sand drains, jacks under the columns, the typhoon of 2018).
2. **Brooklyn Bridge, New York**: the engineer never came back to the bridge; his wife carried it across (free from 20 January; check `spacing.py`).
3. **Sydney Opera House**: they started building before anybody knew how to build the roof.
4. **CN Tower or Space Needle**: one long pour, a helicopter called Olga.
5. **The dome of Florence**: a dome nobody knew how to hold up, by a goldsmith who would not say how.
6. **Mackinac Bridge, Michigan**: five miles across ice, wind and a deck you can see through.
7. **Venice MOSE barrier**: gates that lie on the sea floor and stand up on air.
8. **Aswan, the whole rescue**: only if the Short about Abu Simbel is older than 30 days.
9. **The Holland Tunnel, New York**: how to let 40,000 cars breathe under a river.
10. **The Falkirk Wheel, Scotland**: it lifts 600 tons of boats and water with the power of a few kettles, because Archimedes was right.
11. **The Channel Tunnel**: two teams that must meet under the sea (free from 23 January).
12. **Saint-Nazaire bridge, Akashi, Oresund, Millau**: choose the one with the best turn.
