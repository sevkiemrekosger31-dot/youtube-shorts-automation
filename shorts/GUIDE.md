# Prepared Shorts: how to make the next ones

Every file here is one finished Short: `shorts/<id>.py`, where `<id>` is a row of `short_topics.json`. The planner takes
the next unused one twice a day, in the order of that file. A prepared Short costs no API request except its voice
(about 1 cent). Audience: United States. English only. The look is the look of the long films and comes from `cutaway.py`.

## Direction from 29 December 2026

The owner asked for this. It comes before older remarks in this file about what to choose.

- The channel tells in detail how FAMOUS structures were built: works that most people in the USA, Britain or Europe know by
  name, plus the giants of China whose size alone is the story. Bridges, dams and water barriers, churches and cathedrals, canals,
  tunnels, huge metros, and landmarks of the same rank. No little-known structures any more. Churches are engineering here:
  neutral on religion.
- Mix the kinds and the countries: never two neighbors of the same kind or from the same country, counting the older prepared Shorts.
- Skip what already has a file, a row, a film or a published video (`.karmavibe/history.json`).
- The owner's Turkish channel has Marmaray, the Eurasia Tunnel, the Great Wall, the Leaning Tower of Pisa, the Pantheon, Venice on piles,
  Stonehenge, Petra, Machu Picchu, the Taj Mahal, the Mostar Bridge and the great mosques. Leave them out here.
- Tell each Short as the answer to ONE question about how the thing was built or how it works. Line 1 is the obstacle or the fact that seems
  impossible. Then the solution in the real order: every line is one action that the picture shows at the same moment, solves one
  problem and brings up the next. The surprising fact is the turn, the step that nobody expects. The last line finishes the answer and
  runs back into the opening. If the sources support no building question, ask how it stands, moves or survives.
- Every Short keeps its own opening, order and ending. At most one in three asks "How do you", and neighbors never share a sentence
  pattern. Never copy words, titles or pictures of another channel.
- Order: Shorts are released in the order of `short_topics.json`, only the same structure waits until five others are out. The new
  rows alternate there with the older prepared Shorts. New rows for this direction go before the older rows that have no file.
- Captions turn number words into digits. "eighteen fourteen" becomes 32 and "the fifteen hundreds" becomes "15 hundreds", so say
  such years in another way ("about two hundred years ago") and put the year in the label.

## The file

One call, nothing else. No imports, no other code. Best examples: `vault.py` (Golden Gate, Hoover, Shanghai, Three Gorges).

```python
topic('hoover-nobody-is-buried-inside',
      'Title, under 70 characters, a question or a claim',
      'One teaser sentence, 10 to 35 words.',
      'land',                                  # land (ground y=790), water (bed y=790, surface y=700), bench (blueprint)
      ['https://source-one', 'https://source-two'],
      ['Tag', 'engineering', 'how it works'],
      """
Hook title|Line one, spoken.
Label|Line two, spoken.
...
""", """
establish|cue words|raise|block concrete 104 338 46 452 2 466|wheel steel 62 262 130 130 2 466
detail|cue words|slide|arrow brass 392 236 118 40
section|cue words|trace|2
""", 'risk excerpt', [['cause excerpt', 'effect excerpt'], ['cause excerpt', 'effect excerpt']], 1, [726, 'tall'])
```

After the takes: `risk` (what could go wrong), two `links` [cause, effect], `focus` (zero-based take shown with the
question), `size` ([feet, 'tall' or 'wide'] of the finished drawing, or None). Risk, causes and effects are exact spoken
excerpts of 2 to 8 words, in story order, between line 2 and the line before the last, effect at most 2 lines after its cause.

## Words

- 9 to 12 lines, 100 to 140 words, 3 to 22 words a line. 45 to 55 seconds. One striking claim, then ONE or TWO surprising
  facts and the physical reason. A small treat, not a lecture.
- Line 1: a statement of 5 to 12 words that sounds impossible or wrong, and is true. No question. It must make a thumb stop.
- A concrete number within the first three lines. Exactly one question in the whole script, in line 2, 3 or 4.
- Then one small step per line, cause before effect. Talk like a sharp friend: contractions, concrete verbs, no hype words.
- Last line: 3 to 14 words, repeats the key noun of line 1 and closes the loop, so that the video can start again.
- Numbers are spelled out in the spoken line. Labels (under 24 characters) use digits, for example `726 ft`. The first
  label is the big title: 2 to 4 words.
- Feet, miles, pounds, Fahrenheit. Every number and claim needs a source that you opened. If sources differ, say "about".
  Leave out what you cannot confirm, or pick another angle. Deaths and accidents: neutral, never a joke.

## Drawing

One take per line, except for the first two lines and the last one: `camera|cue|action|part|part...` (1 to 4 parts).

- The cue is 1 to 4 consecutive words of that line. The action starts there.
- Cameras: establish follow detail section overhead. Use establish and at least two detail or section takes.
- Actions: lift lower slide stack raise spin swing pump flow trace fit reveal. Spin: wheel gear disc blade ring. Flow: tube
  wire cable. Pump: piston. Swing: beam blade panel (a tall one hangs like a pendulum, with the rest of its row).
- At least 4 takes add new parts and at least 3 different actions are used. A take that looks at earlier parts names their
  take number: `section|lags behind|swing|2`.
- A part is `shape material x y width height [count spacing]`. Integers, x 40 to 680, y 235 to 830 from the top, standing on y=790.
- Shapes: block arch dome roof beam truss cable wire wheel gear piston tube blade panel window disc taper wedge sag hangers
  hull ring arrow. `taper` is a tower that narrows, `wedge` a dam section with its upright face left, `sag` a main cable from tower
  top to tower top, `hangers` its ropes in the same box, `hull` a ship, `ring` a tunnel section, `arrow` a force (left with a negative
  width, down if taller than wide), block of glass or steel a building with floors, block of water a lake.
- Materials: steel brass copper timber stone marble brick glass water rubber slate concrete.
- Together the parts must form the structure so that anybody recognizes it at first glance, with its real proportions.
  Draw what the line says. Parts that touch in reality touch in the drawing. Nothing floats.

## Before you finish

1. `python3 vault.py check` passes. It runs every rule above.
2. `python3 vault.py sheet <id> /some/folder/<id>.jpg` and open the picture. Each row of three frames is one line.
3. Fix: a structure that nobody would recognize, labels on top of each other or on the title, a frame where the words and the
   drawing disagree, empty frames, parts that float or poke out. Draw again until it is right.
4. Read the script aloud in your head. Would you watch it to the end? If the first line doesn't surprise you, rewrite it.
5. `python3 -m unittest test_cutaway test_recovery test_detail` passes. These tests run before every release, so one broken
   file here would stop the daily Shorts.

## Keeping the stock full

`python3 vault.py left` counts the unused ones (the log is `.karmavibe/history.json`). Write the next rows of
`short_topics.json` that have no file yet, from the top. When fewer than 10 rows are left, add 12 new rows at the end with the same
fields: true surprises about famous giant structures, at most two per structure, half of them American, `proof` with words that
really stand on the source page. Best are structures that also have a long film: add its address as `film`.
