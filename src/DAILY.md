# Daily routine (B1 Praxis)

The word list is complete (5544 words, all with 3 meanings, 3 sentences and synonyms). Each day: (A) check quality, (B) add one new ÖSD B1 practice set. Finish A before B. Never rewrite history or force-push. Never write phone, email or birth date into any file.

Commit with author `JH Probas <jhprobas@users.noreply.github.com>` (`git config user.name "JH Probas"; git config user.email jhprobas@users.noreply.github.com`), then `git push`.

## A. Quality check

1. `cd src && python3 check_words.py` lists problems and ends with `problems N`.
2. If `problems 0`: nothing to do in A.
3. Otherwise fix what is clearly wrong:
   - Misspelled headword: add a line `old<TAB>new` to `fixes.tsv`, then `python3 fix_words.py` (renames the key, or drops it if the correct word already exists).
   - Bad meanings, sentences or synonyms: edit that word's line in `words/*.txt` by hand.
   - A real word the check wrongly flags: add it to `OK` in `check_words.py`.
   - Anything you are not sure about: leave it and report it.
4. `python3 ex_build.py && ./build.sh` must print `bad 0`, and `check_words.py` must print `problems 0` (or only the problems you are reporting).
5. Append to `PROGRESS.md`: `- YYYY-MM-DD: quality check, fixed N` and commit `Quality check YYYY-MM-DD: fixed N`. Skip the commit if nothing changed.

## B. One new practice set

1. Next file is `sets/sNN.json` (one higher than the newest). Read the newest set in full and copy its structure exactly: same keys, same shapes, same item counts (L1 6, L2 6 with 2 texts, L3 7 items + 10 ads, L4 7, L5 4, H1 5 texts with 2 tasks each, H2 5, H3 7, H4 8; S1, S2, S3 with a model answer).
2. Pick a new everyday theme not yet used (see the `name` of each set), e.g. Wohnungssuche, Behörden, Bank und Post, Hotel und Urlaub, Arzt und Apotheke, Schule und Kinder, Feste in Österreich, Sport im Verein, Auto und Werkstatt, Freundschaft.
3. Write all texts yourself at B1 level in the ÖSD style (Austrian and Swiss places welcome). Every answer must follow from the text. Mix the answers: roughly half R/F and J/N each, a/b/c spread out, exactly one L3 situation with answer 0.
   Also fill `EV`: for tasks 1-6, 7-12 and 27-30, the exact sentence copied from the text that proves the answer (for a false statement: the sentence that shows it is false). It is marked yellow after hand-in; the build stops if one is missing or not in the text.
4. `python3 build_sets.py && ./build.sh && python3 check_words.py` must run without errors and end with `problems 0`.
5. Check in headless Chromium (Playwright): open `../index.html`, choose the new set, open Lesen Teil 1 and Hören Teil 1, answer one question each, confirm no page errors.
6. Append to `PROGRESS.md`: `- YYYY-MM-DD: new practice set NN „<name>“` and commit `Practice set NN: <name>`, then push.
