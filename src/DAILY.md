# Daily update routine (B1 Praxis)

Goal: every day add 1000 words, each with 3 meanings, 3 practice sentences with English translation and 3-4 German synonyms with English meaning, rebuild the app, push.

Work in 20 groups of 50. Finish steps 1-3, 5 and 6 for one group before starting the next, so a run that stops early keeps its finished groups. Do step 4 once, after the last group. If fewer than 1000 words are left, add all that remain.

1. `cd src && python3 next.py 50` lists the next words (B1 first, then A2, then A1).
2. Write `src/words/<NNN>.txt` (next free number, e.g. `b1_005.txt`), one line per word:
   `key|meaning1;meaning2;meaning3|German sentence=English translation|sentence 2=translation|sentence 3=translation|synonym1=meaning;synonym2=meaning;synonym3=meaning`
   - `key` is the first field printed by next.py (lowercase base form, copy exactly).
   - Exactly 3 meanings, exactly 3 sentences (B1 level, short, using the word), 3 or 4 German synonyms, each followed by `=` and its short English meaning (closest related words if no real synonym).
   - Write the lines yourself; do not generate them with a script.
3. `cd src && python3 ex_build.py && ./build.sh` must print `bad 0`. This writes `ex.json` and `../index.html`.
4. Quick check: open `../index.html#woerter` in headless Chromium (Playwright), search one new word, tap it, confirm no page errors.
5. Append a line to `PROGRESS.md`: date, words added, total done.
6. Commit with author `JH Probas <jhprobas@users.noreply.github.com>` (`git config user.name "JH Probas"; git config user.email jhprobas@users.noreply.github.com`) and message `Daily update YYYY-MM-DD: +N words (X/5605)`, then `git push`. Never rewrite history or force-push.
7. Never write phone, email or birth date into any file.
