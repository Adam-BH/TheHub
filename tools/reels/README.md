# Reels: how to make them

For any agent, when Adam asks for "reels" of a matière. Goal: the same style and quality for every subject.
Reference results: `pages/gl3/sem1/logique/extra/reels.html` (`scripts/logique.py`) and, for diagrams and code, `pages/gl3/sem1/conception/extra/reels.html` (`scripts/conception.py`).

## 1. What Adam gets

- One page per matière that scrolls like TikTok: `pages/<niveau>/<semestre>/<matiere>/extra/reels.html`, videos and posters in `extra/reels/`.
- Vertical videos, 1080×1920, 30 fps, about 70 to 120 s each, one idea per reel.
- Chapters he has already studied: 1 reel per chapter at most, as a quick recap. New chapters: in detail.
- Every TD exercise on the scope gets solved in a reel. Number of reels follows the content (Logique: 23 for 7 chapters).

## 2. Connectors and tools

| Need | Use | Note |
|---|---|---|
| Course content | 9rayaCTX folder on Adam's PC, then Google Classroom, then Drive | this year's Classroom first |
| Voice | **Kokoro**, free, runs locally (`pip install kokoro-onnx soundfile`) | voice `af_heart`, speed 0.96, set at the top of `build.py` |
| Animation | `engine.html` filmed with Playwright and Chrome | needs the Poppins and DejaVu Sans fonts |
| Editing | ffmpeg | |
| Publishing | the bridge, see `AGENTS.md` section 7 | |

No connector is required beyond access to the course. **ElevenLabs is not used**: the free plan (10,000 credits a month) barely covers one subject, and the cloud workspace could not download its audio.
Voice model files (not in the repo), from https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 : save `kokoro-v1.0.onnx` as `kokoro.onnx` and `voices-v1.0.bin` as `voices.bin` in this folder.

## 3. Method

1. **Read everything first**: all the slides on the scope, the TD and their corrections. Render slides that are images or that lose symbols (¬, ∀) and look at them.
2. **List the reels** in course order: id, chapter, title. Put each TD exercise right after the reel that teaches its method.
3. **Write** `scripts/<matiere>.py` (copy the shape of `scripts/logique.py`; the bricks are explained in `dsl.py`). Two bricks for code subjects: `K` (several lines of code, 43 characters per line at most) and `U` (UML class diagram, laid out from a list of boxes and links). `scripts/conception.py` shows both. For C and hardware: `KB` (C code as is, highlighted lines) and `G` + `UG` (chronogram, revealed step by step with the voice), shown in `scripts/bas-niveau.py`.
   For multiple-choice questions: `QZ` (question, options, 5 s to answer, then the answer), and `dire(R, SAY)` to pronounce acronyms everywhere. Example: `scripts/dotnet.py`.
   For graphs, automata and Petri nets: `GV` (draws nodes and arrows), `FR` + `FF` (a figure that changes in place, step by step, with the voice) and `TB` (small table under the drawing). Examples: `scripts/recherche-operationnelle.py` (Dijkstra, Ford, Floyd, Kruskal, drawn and calculated by the script itself), `scripts/modelisation.py` (Petri), `scripts/reseau.py` (communicating automata). Show **the idea first**, then the steps.
   **DS or exam:** write the chapter as `'Ch3 – DS'` or `'Ch7 – EXAMEN'` (or `'DS 2025'`, `'Examen 2026'`). The engine then shows a blue DS or red EXAMEN badge at the top of the video.
4. **Check every result** by redoing it: tables, proofs, calculations. Where the slides and a correction disagree, or an exercise has no official correction, say so in the reel or in `META['note']`.
5. `python3 build.py <matiere>`: voice and timing. Slow (over 10 min for 17 reels): run it in the background.
6. `python3 render.py stills <matiere> 01 02 …`: **look at each `m.jpg`** before filming. No cut text, nothing under about 34 px, no empty scene. The printed list shows the formulas that were shrunk.
7. `python3 render.py film <matiere> 01 02 …`: (it skips a reel whose `work/<matiere>/final/<id>.mp4` exists: move the old file away first to film it again) about 1 to 1.5 min per reel; two processes at once is fine.
8. Copy `work/<matiere>/final/*` to `extra/reels/`, then `python3 feed.py <matiere> <path>/extra/reels.html`. It writes the page **and** adds the matière to `assets/reels-data.js`, so the reels also show up in `reels.html` (all matières together) and on the home page. Commit both.
   The player is shared: `assets/reels.js` and `assets/reels.css`. Never copy it into a page. `<matiere>` must be the id used in `assets/catalog.js`.
9. Catalogue entry of type `extra`, `node tools/check.js --write`, test at desktop width and at 390 px, publish.

## 4. Shape of a reel

**Two rules Adam asked for (31/12/2026), for every subject:**

- **Never hide what he needs while solving.** The statement, the data, the rules and the earlier lines stay on screen during the whole solution. Put them in a `Q('line 1', 'line 2', …)` brick, the dashed box at the top, or list them in a `PIN` table at the end of the script and call `epingler(R, PIN)`, as in `scripts/logique.py`. All the steps of one solution stay in one scene, never split over two. Before filming, check each solution still with this question: can I follow the last line without going back?
- **Slow enough to follow.** Keep the pace set in `build.py` (voice 0.96, 0.55 s after a sentence, 0.95 s after a proof line, 0.7 s between scenes). Do not speed it up to save time.


1. **Hook** (`H`): a question or a surprising claim, one red word. Never "In this video".
2. **Real-life picture** before the formal version (coin + machine = modus ponens, "everyone has a mother" = Skolem function).
3. **The idea**, one brick at a time, each appearing when the voice says it.
4. **The prof's own example**, with her letters and notation.
5. **The trap**: the mistake that costs marks, or a case that works against one that fails.
6. **Your turn**: an exercise and a 5 s countdown (`W`), "Pause here".
7. **Solution**, line by line, with the source of each line.

Follow the "explain from zero" rule: no symbol before it is explained, say what each name means.

**The last two reels of a subject prepared for an exam:**

1. *Which chapter is this question?* What each chapter covers and what he must know how to do, the words that give the chapter away, the pairs he could mix up side by side, then a drill on real exam questions.
2. *A past exam, step by step.* The most recent full exam found. Every question, statement always visible. This one may last 4 to 6 minutes. Longer: split it in two reels at the end of an exercise.

Look for past exams in `_system/past-exams.md` of 9rayaCTX (all the Drives, per subject; the class Drive opens only in Chrome, account /u/2). Prefer the latest paper **of this year's teacher**. Check the teacher's name: say it when the exam is by another teacher. Do not name teachers on the public site.

## 5. Style

- **Language:** simple English, course terms in French (théorème, déduction, clause vide). Page buttons in French.
- **Sentences:** short, spoken, one idea each. Read formulas aloud in words ("A implies B"), show the symbols on screen.
- **Screen:** 3 to 6 bricks per scene, few words. The voice explains, the screen shows.
- **Look:** flat pastel background, one colour per chapter block (`META['bg']`), ink `#211C15`, red `#C9351F`, blue `#2B4FB3`, green `#23704A`, Poppins bold, dark band for formulas, white card for definitions. Red = trap or key word, green = correct, blue = justification.
- **Captions:** always on, word by word, 4 or 5 words at a time. **Sound:** a soft tap when a brick appears, no music.
- **Bottom of the frame** (below y = 1650) stays empty: the page buttons sit there.
- No real people, logos or copied characters.

## 6. Limits to know

- Acronyms: list them once in the `SAY` table at the end of `scripts/bas-niveau.py` (ISR → “I S R”) instead of writing `{ISR|I S R}` in every sentence.
- An agent cannot hear the voice. Tell Adam, and ask him which words sound wrong. Write the letter A as `^A`, and French words in `[ ]`.
- Keep each video under about 4 MB, and never commit `work/`, the voice model or course files: the repo is public.
- The bridge takes patches under 25 MB: split the videos over several commits, page last.
- Every video replaced stays in the git history, so fix the script and check the stills before filming, not after.
- `U` prints a warning when two boxes touch. It does not see arrows that share a line: on the stills, check that each child points to the right parent.
- Code shown on screen must compile: a method that implements an interface is `public`.
- Sentences are cached in `work/cache`: after fixing one sentence, `build.py` only redoes that one.
- One `FR` figure per scene: with two, `FF` clears the first one.
- If the course draws it (FSM, graph, network), the reel must draw it too, with `GV`. A table alone is not enough (Adam, 2027-01-02).
- `SVG` drawings go in a `('u', svg, sentence)` brick. `A_()` in `dsl.py` draws the matchstick formulas of Logique, reel 04.
