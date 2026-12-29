# KarmaVibe long films: how to make the next one

Audience: United States. English only. Famous giant structures. Every film cuts one structure open and shows, in
animated cross-sections, how it was built. `burj_khalifa/` is the reference. **Match its look exactly**: same engine,
colors, fonts, chapter titles, captions, hatching, gauges, labels, pace. Do not invent a new style.

## Files of a film (`films/<slug>/`)

| File | Content |
| --- | --- |
| `script.py` | `S=[(scene_id, chapter_title_or_None, [(caption, spoken_or_None, pause_after_seconds), ...]), ...]` |
| `eng2.py` (optional) | your 3D model of the structure; starts with `from eng import *`; set `META['engine']` to it |
| `sc1.py`, `sc2.py` | one function per scene id: `def scene_id(x, t, q, D)` |
| `music.py` | moods and effects, using `common/score.py` |
| `cover.py` | writes `cover.jpg` (1920x1080) into the current folder |
| `meta.py` | title, description, chapters, sources, tags (copy the shape of `burj_khalifa/meta.py`) |
| `sim.py` (optional) | air or water flow simulation with `common/lbm.c` |

Commands (from the repository root, `export FILM_BUILD_ROOT=/home/claude/build`):
`python3 films/common/film.py <slug> draft` (free silent timeline) · `still <scene> out.jpg 2 5 9` · `sheet 3.2`
(whole film as contact sheets in `$FILM_BUILD_ROOT/<slug>/frames`) · `lines` (one still per spoken line) · `cover`. Never run `voice`: it costs money and runs in GitHub.

## Script rules

- 1,350 to 1,700 spoken words, 13 to 16 scenes, at most 10,500 bytes of spoken text (voice is billed per byte). Final length 10 to 13 minutes.
- Scene 1 has no title: a fact that sounds impossible, what makes it dangerous, three short questions, then
  "Today, we're slicing the X open..." with pause 3.2 (the big title appears there). Last scene has no title: recap in
  three images, then "So what should we cut open next? Tell me in the comments." with pause 6.0 (end screen space).
- Each chapter answers one question and leaves the next one open. One idea per line, 6 to 24 words. Talk like a sharp
  friend: contractions, short sentences, concrete verbs. No hype words, no "engineering marvel", no lists of adjectives.
- Feet, miles, pounds, gallons, degrees Fahrenheit in speech and on screen. "metric tons" where the source is metric.
- `spoken` spells out every number, date and abbreviation the way it is read aloud; captions keep digits.
- Include the people: who designed it, who built it, who died or was displaced, attributed and neutral.
- Every number needs a source you opened. Prefer engineering papers, owner or government sites, museums. If sources
  differ, say "about". Leave out what you cannot confirm. Put the sources in `meta.py`. Never claim a record without its date.
- Keep each fact's physical reason: what would fail, what they did, why it works.

## Drawing rules

- `q[i]` is `[start, end]` in seconds of line i inside the scene, `D` the scene length. Everything is timed from `q`,
  never from fixed seconds, because the real voice changes the timing. Start a drawing 0 to .4 s before the words that name it.
- Something must move or change every 2 to 4 seconds: build up, cut, pour, lift, count, zoom, flow.
- Show the thing being said. A cross-section of the real part with its real proportions, people for scale (`human`, 5 ft 10 in = 1.78 m).
- Work in meters inside models and pixels on flat diagrams. Label in feet.
- Safe area: x 72 to 1690, y 120 to 880. Captions live at y 890 to 1010. The gauge uses x > 1720, so keep labels left of 1690.
- `from eng import *` gives: `W,H,FPS`, easing `cl ss eo sg(t,start,dur) win(t,a,b,fade) mix mixc`, `Cx` drawing calls
  (`rect poly line circ text tw arrow dim lab hatch conc`), `Cam` 3D camera (`pj p1 sc`), `Keys` camera keyframes, `prism`,
  `geom`, `sky(kind)`, `world(x,cam,...)`, `ground`, `human`, `note`, `gauge`, colors in `P`. `from parts import grid,panel,streaks`.
  Read `common/eng.py` and `burj_khalifa/sc1.py`, `sc2.py` before writing.
- Cut concrete is `conc()` (coral with hatching), steel is `'steel'` yellow, water `'water'`, good or solution green `'good'`,
  danger `'cut'`. Dark blueprint background `sky('flat')` plus `grid(x)` for diagrams, dusk world for the 3D shots.
- The 3D structure must be recognizable at first glance and must be cut open at least twice in the film.
- `eng.gauge` draws the Burj Khalifa. Write your own small gauge of your structure in the same place and style, or none.
- No logos, no flags of companies, no real people's faces, no text in the pictures except labels.

## Before you finish

1. `draft`, then `sheet 3.2`. Open every sheet and look at it. Then look at full-size stills of every scene.
2. Fix: labels that touch each other, the caption box, the gauge or the frame edge; empty frames; a drawing that does not
   show what the caption says; anything cut off; low contrast text.
3. `python3 films/common/film.py <slug> cover` and look at it at 320 pixels wide. Three or four huge words, the structure cut open, one number.
4. The description must pass: `python3 -c "..."` is not needed, `film.py <slug> check` runs it in GitHub. Keep under 4,900 bytes, no `<` or `>`.

## Putting it in the queue

1. Add the folder name at the end of `films/queue.json`. The order of that file is the release order, one film every 3 days.
2. `python3 films/common/test_films.py` must pass.
3. Commit only `films/<slug>/` and `films/queue.json`, open a pull request and merge it when no Shorts run is active
   (`gh api "repos/OWNER/REPO/actions/runs?status=in_progress"`), because a running Short writes its log to main.
4. GitHub does the rest: it records the voice (about 15 cents, once), renders and publishes at 2 pm New York.

## Next films

In this order. Leave out what `films/` already holds. Since 29 December 2026 the owner wants FAMOUS works, told in detail as
"how it was built": bridges, dams, churches, canals, tunnels, huge metros and landmarks that most people in the USA, Britain or
Europe know by name, plus the giants of China. Never the same kind or the same country twice in a row. After the list ends, pick more of these.

Panama Canal · Brooklyn Bridge · Channel Tunnel · Statue of Liberty · Sagrada Familia · Grand Coulee Dam · London Underground ·
Gateway Arch · Suez Canal · New York City Subway · Eiffel Tower · Mackinac Bridge · Notre-Dame and its rebuilding · Huajiang Canyon Bridge ·
Thames Barrier · Empire State Building · Gotthard Base Tunnel · Tower Bridge · Holland Tunnel · Millau Viaduct · Sydney Opera House ·
One World Trade Center · Akashi Kaikyo Bridge · Taipei 101 · Petronas Towers · Willis Tower · Itaipu Dam · International Space Station
