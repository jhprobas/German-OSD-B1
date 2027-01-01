# B1 Praxis redesign: audit and plan

## Versions
- **1.2.1**: cleanup of the current app (this file's phases 2–5). Stays the live app until the exam (15–25 Jan 2027).
- **2.0**: the new app from the doc "B1 Praxis redesign plan" (four places Heute, Lernpfad, Prüfungen, Bibliothek; Stufen; Next.js). Wireframes first, on the Design canvas "B1 Praxis 2.0 wireframes".

Goal (from JH, Dec 2026): turn the MVP into a full responsive web app (desktop + mobile). Testers say it feels unorganised and should be structured level by level.

Keep this file up to date after each change, so a later session can continue without the chat history.

## Audit (14 Dec 2026)

Screens checked at 390 px (phone) and 1280 px (desktop): Start, Prüfung, Lesen, Hören, Schreiben, Sprechen, Wörter, Karteikarten, Redemittel, Fortschritt, Einstellungen. No script errors.

Works well
- Clear visual language: black ink, white paper, yellow highlighter, Newsreader titles. Readable type, big touch targets.
- Task screens (Lesen/Hören) are strong: text and questions side by side on desktop, Text/Aufgaben switch on phone, timer, evidence highlighting.
- Every German word is tappable with meaning and pronunciation.

Problems, most important first
1. **No level structure.** 5,544 words exist only as one flat list with A1/A2/B1 filter chips. B1 alone is 2,159 words in one scroll with "Mehr laden". Learners can't see where they are, what is next or when a level is done. This is the "unorganised" feedback.
2. **Too many top-level places.** Seven destinations (Start, Prüfung, Wörter, Redemittel, Fortschritt, Karteikarten, Einstellungen). The phone bar shows five, so Karteikarten and Einstellungen hide behind small icons on Start only. Karteikarten is reached from three different places.
3. **Prüfung page stacks four layers of choice** before a task: set carousel (only 3 of 20 visible on phone), a set card with "Nächster", two "komplett" buttons, then the module accordion, then result links detached at the bottom. Sets are in creation order, not by difficulty or theme group.
4. **Progress has no word or level dimension.** Fortschritt shows exam modules only. "Wörter sicher" is one number with no per-level view.
5. **Settings leak into content.** The voice choice (Männlich/Weiblich) sits at the top of Wörter, Karteikarten and Redemittel.
6. **Desktop width is uneven.** Prüfung accordion is capped at 760 px while the cards above use the full width; Wörter list is capped at 760 px with empty space on the right.
7. Minor: a toast stays visible after navigating to another page.

## Plan

Information architecture (target)
- **Start**: today's plan (continue lesson, due cards, one exam part), countdown.
- **Wortschatz** (by level): A1 → A2 → B1, each split into lessons of 30 words in textbook order. Lesson = word list + "Lektion üben" (flashcards for those words). Progress per lesson and level. Search across all levels.
- **Prüfung**: sets grouped, one clear "start" per module.
- **Redemittel**: unchanged content.
- **Fortschritt**: exam modules + words per level.
- Einstellungen behind an icon on every page; voice choice only there and on lesson/flashcard pages.

Phases
1. Wortschatz by level and lesson, lesson flashcards, "continue lesson" on Start, per-level progress on Fortschritt. **(done 14 Dec 2026)**
2. Navigation: one consistent menu on desktop and phone; Karteikarten inside Wortschatz; Einstellungen icon everywhere. **(done 14 Dec 2026)**
3. Prüfung page: simpler set picker (grid/list on phone), one start button per module, results inside each module. **(done 14 Dec 2026, 1.2.1)**
4. Desktop layout pass: consistent content widths, two-column where it helps (Wortschatz lesson list + word detail). **(done 14 Dec 2026, 1.2.1)**
5. Polish: toasts cleared on navigation, empty states on Fortschritt, final phone and desktop check. **(done 14 Dec 2026, 1.2.1)**

## Status log
- 14 Dec 2026: audit written. Phase 1 built.
- 14 Dec 2026: re-audit after phase 1 (phone 390 px, desktop 1280 px). New findings: Einstellungen rows broke one word per line on phone (span rule hit the word-tap spans); toast stayed visible across pages; Karteikarten had no active menu item.
- 14 Dec 2026: phase 2 built. Same five items on desktop and phone (Start, Prüfung, Wörter, Redemittel, Fortschritt). Karteikarten removed from the sidebar and counts as Wörter. Einstellungen: bottom of the sidebar on desktop, gear icon top right of every page on phone (hidden on exam task pages and on Einstellungen). Voice switch removed from Redemittel (kept on lesson and flashcard pages). Toast cleared on navigation. Einstellungen rows fixed on phone; summary text spacing fixed.
- Next: phase 3, Prüfung page.
- 14 Dec 2026: 2.0 wireframes v1 on the Design canvas "B1 Praxis 2.0 wireframes" (https://claude.ai/artifact/UDzuq1hnaS6mSCPmfCr7e1): 17 grey-box screens. Heute in 3 directions (A path-first, B today-first = recommended, C module cockpit) + Heute desktop; onboarding (welcome, time and exam date, placement); Lernpfad mobile + desktop; focus practice Lesen Teil 2 (desktop split, mobile Text/Fragen); Prüfungen, Hören pre-check, Ergebnis, Bibliothek, Profil. Each row has a sticky naming the UX laws applied (Hick, Fitts, goal-gradient, Jakob, Miller, Tesler, progressive disclosure, chunking, Zeigarnik, common region, cognitive load, Doherty, Von Restorff, peak-end, Postel, serial position). Screens link to each other for click-through. Generator: design/wireframes-2.0/screens.py.
- Next for 2.0: test the 3 Heute directions with learners (interview kit doc), pick one, then mid-fidelity with the 1.x look, then build.
- 14 Dec 2026: JH chose Heute direction **B (today first)** for 2.0. Mid-fidelity Heute B (phone + desktop) added to the wireframe canvas in the 1.x look (Newsreader + Inter, ink on white, yellow only on the countdown). Generator: design/wireframes-2.0/midfi.py.
- 14 Dec 2026: 1.2.1 phase 3 done. Prüfung: current set card with "Satz wechseln" opening a grid of all 20 sets (2 or 4 columns, numbered, practice count); four module cards (Lesen, Hören, Schreiben, Sprechen), each with one main start button and "Einzelne Teile"; results show inside the Lesen and Hören cards once a part is done. Removed: set carousel, "Nächster", separate komplett cards, result links at the bottom. Also fixed: the phone gear icon showed at the bottom left on desktop.
- Next: 1.2.1 phases 4 and 5; 2.0 mid-fidelity of the other screens.
- 14 Dec 2026: 1.2.1 phases 4–5 done, tagged v1.2.1. Desktop: Einstellungen capped at 760 px; other pages keep the full column. Ergebnis badge fixed (words ran together and repeated "nicht bestanden"; chips now space their words). Fortschritt empty module cards link to "Teil 1 üben". Exam task pages (Lesen, Hören, Schreiben, Sprechen, Ergebnis) hide the phone tab bar, like the 2.0 focus mode; the back button stays. Highlighter "Löschen" button now hidden when nothing is marked. Checked all main screens at 390 and 1440 px; word tooltips still open (2 taps phone, 3 clicks desktop).
- 14 Dec 2026: 2.0 mid-fidelity added for Lernpfad (phone + desktop) and focus practice Lesen Teil 2 (desktop split + phone Fragen tab), same 1.x look. Heute MF screens now link to them. Generator: design/wireframes-2.0/midfi2.py. Note: the v1.2.1 git tag could not be pushed from the session (connection refused tag pushes); create it on GitHub if needed.
- Next for 2.0: mid-fidelity of Onboarding, Prüfungen, Hören player, Ergebnis, Bibliothek, Profil; then the build (Next.js) per the plan doc.
- 14 Dec 2026: 2.0 mid-fidelity complete for all key screens: Onboarding (welcome, time and exam, placement result), Prüfungen, Hören in exam mode (player with plays left, no rewind), Ergebnis, Bibliothek, Profil (phone). Together with Heute B, Lernpfad and practice: 18 mid-fidelity screens. Generator: design/wireframes-2.0/midfi3.py.
- Next for 2.0: build. Start a Next.js + TypeScript app in a new folder `app2/` in this repo (static export so it runs on GitHub or any host without a server), port the content JSON, build Heute, Lernpfad, practice (Lesen first) and Bibliothek from the mid-fidelity screens. Accounts (Supabase) and recorded voices need JH's accounts.
- 14 Dec 2026: **2.0 alpha built** in `app2/` (Next.js 16 static export, TypeScript, Tailwind 4, Zustand, Zod). Done: onboarding, Heute B, Lernpfad (Lesen: 4 Stufen, 12 steps), Lesen practice for all 100 parts (20 sets × 5 Teile, 4 task types) with instant feedback and evidence marking, Prüfungen, Bibliothek (search, 186 lessons, word details with meanings/synonyms/sentences, flashcards with spaced repetition), Profil, word tooltips. 510 static pages. 32 Playwright tests pass on phone and desktop incl. axe (no serious issues). First-load JS on Heute ~190 KB gzip (mostly React/Next; plan target 150 KB, revisit later). Not yet: Hören, Schreiben, Sprechen engines, placement check, accounts (Supabase), recorded voices. See app2/README.md.
- Daily GitHub task moved to 7:55 Dhaka (push lands by 8:00).
- 14 Dec 2026: 2.0 moved to its own repo **jhprobas/German-OSD-B1-v2** (for Vercel). Self-contained: content in `data/` (copy of src/*.json from this repo + fw.json). `app2/` here stays as the earlier copy; new 2.0 work goes to the v2 repo. Supabase project ref: vehxteqgrgmwwhqmossj (anon key still needed).
- 14 Dec: Onboarding boards (wireframe + mid-fi, 6 screens) now show a small English line under every German text, button and option. Text links on these screens raised to 44 px. Canvas version 1797235817-91e7.
- 14 Dec: 2.0 app onboarding now shows English under German text; follows Profil > Englisch unter Texten (on by default). 36 tests pass.
- 15 Dec: Hören built in 2.0 (v2 repo, commit "Hören: player..."). Routes /ueben/hoeren/[set]/[teil]/ for all 20 sets x 4 Teile (590 static pages). Set 1 plays the original recordings (public/audio, 35 MB); sets 2-20 use the computer voice from the script (same player, repeats per exam rule). Prüfungsmodus (no rewind, default) and Übungsmodus (10 s back, 0,85x, transcript after review). Answers saved as attempts H-<set>-<teil>; points via the same 30-item table. Prüfungen set page now has a Hören card. Canvas: 3 new Hören boards + 12 px labels. 44 tests pass. NEXT: Lernpfad and Heute for Hören, then Schreiben, Sprechen.
- 18 Dec: 2.0 now has **Hören in Lernpfad and Heute**: Hören tab with the same four Stufen (4 strategy cards at /lernpfad/hoeren-strategie/n/, Teil für Teil with 60 %, Unter Zeit = two full Hören sets at 60 points, Generalprobe = set 1). Heute picks today's focus module = the weaker one (ties alternate by day, new users start with Lesen); Bereitschaft and Dein Weg show Hören. New **Konjugation** in Bibliothek (/bibliothek/konjugation/): 8 rules (endings, extra e, s-stems, vowel change, special forms, modal verbs, separable, inseparable), 68 verbs (60 from the shared tables checked form by form + modal verbs/werden/wissen), tap-rows on phone and table on desktop with irregular forms highlighted, 10-question quiz per group with the rule shown after each answer (results stored as K-<group>). 54 tests pass.
- Next: Schreiben and Sprechen engines + designs; canvas fixes (tap targets, dead links, Ergebnis tab bar, Konjugation boards).
- 18 Dec: 2.0 **Schreiben** built: /ueben/schreiben/[set]/[teil]/ for 20 sets x 3 texts (60 pages). Task + guestbook post, Inhaltspunkte to tick, textarea with live word count and bar (60 % line = 80 % of target), timer that starts with the first letter and never locks, Bausteine inserted at the cursor (name from Profil replaces the sample name), draft saved on the device. Prüfen = self-check (ticked points + keyword checks + length) with Mustertext side by side; result stored as S-<set>-<teil>; Teil counts as done at 75 % of criteria. Copy-text button for the teacher. Schreiben path in Lernpfad (3 strategy cards, Teil für Teil, Unter Zeit, Generalprobe) and Heute now rotates between the weakest of Lesen, Hören, Schreiben. Honest limit: no grammar judgement; readiness bar for Schreiben = share of criteria met. 56 tests pass.
- Next: Sprechen (Teil 1-3 from data.sprechen1/2/3), then canvas boards for Hören, Schreiben, Konjugation and the open canvas fixes.
- 18 Dec: 2.0 **Sprechen** built (all four modules now in 2.0). Teil 1: /ueben/sprechen/1/[n]/ for 21 partner tasks (computer-voice partner, choose and say a reply, plan summary, Redemittel). Teil 2: /ueben/sprechen/2/[n]/ for 36 topics, five slides with notes saved per slide, Redemittel with {T} filled in, timers 15:00 prep and 3:00 talk (guide only). Teil 3: /ueben/sprechen/3/ three reaction blocks with "laut gesprochen" ticks. Generalprobe /ueben/sprechen/probe/ = all three parts with a real person (the app cannot judge speech). Keys P-1-<task>, P-2-<topic>, P-3-1, P-4-1. Lernpfad Sprechen path: strategies, Teil für Teil (3 tasks, 2 topics, Teil 3), Mehr Übung (8 tasks, 4 topics), Generalprobe with partner. Heute rotates among all four modules; Schreiben and Sprechen bars are practice status, not ÖSD points. Fix: practice grids use minmax(0,1fr) so nothing scrolls sideways on phones. 80 tests pass.
- Next: canvas boards for Hören, Schreiben, Sprechen, Konjugation; canvas fixes (tap targets, dead links, Ergebnis tab bar); Generalprobe full mock exam; sign-in test; recording + feedback for Sprechen (Azure key as GitHub Secret) later.
- 2026-12-18: Canvas row 11: Schreiben (write + check), Sprechen (Teil 1 plan, Teil 2 presentation), Konjugation (list + quiz). All ~34 dead "#" links now point to boards, tap targets ≥ 44 px, text ≥ 12 px, audit clean. Still missing on canvas: strategy cards, Karteikarten, dark mode, empty/error/loading states, desktop mid-fi for Prüfungen/Bibliothek/Profil.
- 2026-12-19: Canvas row 12: Generalprobe, strategy card, Karteikarten, empty/error/loading states, dark Heute. Audit clean. Still open: desktop mid-fi for Prüfungen/Bibliothek/Profil, Lernpfad dark/desktop states.
- 2026-12-19: Canvas row 13: desktop Prüfungen, Bibliothek, Profil + Einstufung board. App: Einstufung (15 questions) added to v2 (/einstufung/, entry from onboarding + Profil).
- 2026-12-19: 2.0 dark-mode contrast fix + dark axe tests on 7 screens; Supabase client lazy-loaded (first load ~253 to 190 KB gz). 100 e2e tests pass.
- 2026-12-19: Fehlerheft now also collects missed Konjugation forms (store kmiss, synced; rebuilt from verb + pronoun). Schreiben has no item-level answers, so not included. 102 e2e tests pass.

## 2026-12-21 · Plan after first learner test (friend's 13 notes) — proposed, design before build
Phase 1 fixes: (13) page crash after an answer, likely Chrome page translation breaking React; make app survive translation + mark German exam text translate="no". (11) remove "bald"/"Version 1.2.1" copy; build Lernpfad units for Hören, Schreiben, Sprechen. (12) exam mode by default: answer all, submit, then result on top + review list (question, your answer, right answer, short why); optional "Lösung sofort zeigen" toggle for practice.
Phase 2 design (canvas first): Heute with one ready daily task + time, greeting by name + yesterday, streak copy "Heute anfangen", 1 rest day/week, days-to-exam + per-module readiness (Lesen/Hören from scores, Schreiben/Sprechen as "geübt x/y"), milestone in Dein Weg, short "Teil geschafft" moment, actionable result feedback (strong/weak/next step).
Later: daily reminder via calendar file now, real push notifications later.
- 2026-12-21: 2.0 word tip now shows 3 synonyms + 3 example sentences (DE + EN, each with audio) from ex.json, split per first letter (public/content/ex/*.json, ~40-70 KB gz each).
- 2026-12-22 row 15 + build (ideas from Viobean and Zertifly, own look): every Lernpfad unit open (src/lib/access.ts: PLUS_UNITS / PLUS_SETS + hasPlus() for a later premium plan, empty today); Heute "Dein Plan für heute" (10 Wörter + next unit, one Start); Prüfungsformat grid module × Teil (black passed 60 %+, yellow tried, dashed open) linking to /module/<mod>/#teil-N; module pages with Teil tabs, numbered exercise cards with score, strategy strip, "Ganzes …" tab; Prüfungen "Nach Modul üben"; daily 10 Wörter (/woerter/: B1 first unseen words, flip cards, details with examples + synonyms, 10-question test feeding the review schedule; once-a-day welcome pop-up with "Später"); floating Hilfe panel (FAQ with links + dictionary lookup, no AI server). 130 e2e tests pass.

## STATUS · 2026-12-22 (read this first)
**2.0 is the main app.** Repo jhprobas/German-OSD-B1-v2 (branch main) deploys by itself to https://german-osd-b1-v20.vercel.app. The Vercel project is linked to `German-OSD-B1-v2`; the similar repo `german-osd-b1-v2.0` is an old copy, do not use it.
**Works today:** Heute (plan, streak with rest day, readiness, format grid), Lernpfad (nothing locked), module pages with Teil tabs, Lesen exam mode with review, Hören, Schreiben (form check only), Sprechen (no recording yet), Generalprobe, Einstufung, Fehlerheft (Lesen, Hören, Konjugation), 10 Wörter with test, word tip on every German word (meanings, 3 synonyms, 3 examples), Hilfe panel (no AI), calendar reminder, dark mode. 27 practice sets, 5544 words, 130 e2e tests.
**2026-12-21/22 log:** Vercel relinked to the right repo; word tip always fits on screen; back button on Strategie cards from card 2; row 15 features (above).
**2026-12-22 fix:** the 7:55 job had not updated 2.0 (sets 25-27 missing). Cause: src/content/placement.json was not in the repo until 21 Dec, so the type check failed in every fresh clone. Sets 25-27 synced by hand; the job's steps (npm ci, sync script, build) now pass in a fresh clone.
**Waiting on JH:** Supabase Site URL + Redirect URL, then a sign-in test; GitHub secrets AZURE_SPEECH_KEY and AZURE_SPEECH_REGION for Sprechen recording; tag v1.2.1.
**Known gaps:** Hilfe is not an AI tutor; no push notifications.

### Zeitformen (Präsens, Präteritum, Perfekt) — BUILT 2026-12-22, canvas row 16
- Data and rules: src/lib/zeiten.ts (71 verbs: Präteritum, Partizip II, haben/sein, one Perfekt sentence DE + EN each). verkaufen, leben, bringen added to konj.ts.
- Bibliothek > Konjugation > tab "Zeitformen" (/bibliothek/konjugation/#zeitformen, src/views/Zeitformen.tsx): one line per verb on phones (tap opens audio + example), table on desktop, switch ich / er/sie/es, filters, 8 short rules incl. the Austrian "ich bin gesessen". Yellow = irregular or "sein".
- Quizzes /ueben/konjugation/haben-sein, partizip, praeteritum. Misses use kmiss keys K#<verb>#<quiz id> and show in the Fehlerheft.
- 134 e2e tests pass.

### 2026-12-22 evening · Plan to final UI
- Order: UX test (live app, canvas for layout) -> fix problems in app and wireframes -> visual direction for Heute (2-3 options) -> design system -> final screens in Figma -> update the app.
- 22 Dec: 2.0 **Redemittel** (`/bibliothek/redemittel/`: 115 sentences, tabs Sprechen 1-3, Schreiben, Lesen 4, grouped by situation, du/Sie label) and **Wendungen** (`/bibliothek/wendungen/`: 180 expressions in 12 topics, search DE/EN). Audio per line, 10-question quizzes `/ueben/redemittel/<tab>/` and `/ueben/wendungen/<topic>/`, scores under `R-<tab>` / `W-<topic>`. All texts are newly written in `src/lib/phrases.ts` (v2 repo), NOT synced from 1.x. The old 743-item list was left out on purpose: broken words, wrong translations, and labels that look like a textbook ("Ergänzung zu Kapitel 2"). Quiz never uses overlapping situations as wrong answers (`NEAR`). Quiz mistakes do not go to the Fehlerheft yet. Canvas row 17. 138 tests pass.
- 29 Dec: **Tricks in the practice** (from JH's reel "Sing mit: Personalpronomen", Deutsch With Bab; own rhythm and texts, credit line in the app). `src/components/Rhythm.tsx` (v2): speak-along table, one word per beat, device voice, 3 speeds, "Aus dem Kopf" hides words. A tip gets it with the field `rhythm` in `src/lib/tipps.ts`. New lessons `pronomen` and `praesens` (7 tips now). Trick card after a mistake in the Konjugation and Zeitformen quizzes: `src/lib/tricks.ts`. Not yet: trick of the day on Heute, tricks for Lesen/Hören. Sets 30-35 synced by hand (35 live). Canvas row 20. 156 tests pass.
- 29 Dec (2): **Trick des Tages** on 2.0 Heute, under the streak: one question a day from the Tipps quizzes, guess first, then rule, English and audio; answer kept until midnight (`settings.trick`). `src/lib/trickday.ts`, `src/components/TrickDay.tsx` (v2). A new tip in `TIPPS` joins the rotation by itself. It does not count for the streak. Canvas row 21. 158 tests.
- 30 Dec: new tip `bitten` "Sag mir, frag mich: 12 Bitten" (from a Facebook reel "Learn German A1" JH screenshotted; own explanations): du/Sie speak-along, mir vs mich, 12 quiz questions; the reel's "Antwort mir" is taught as "Antworte mir". 8 tips now. Canvas row 22. 158 tests.
- 30 Dec: **Verben library** (`/bibliothek/verben/`, canvas row 23): 828 verbs with level marks (A1 88, A2 113, B1 238, B2 264, C1 125; B2/C1 outlined = above the exam), search, forms, example, audio, Perfekt quiz per level (scores `V-<level>`). Source `data/verbs.txt`, forms generated by `scripts/verbs.py` into `data/verbs.json` (v2 repo). Verb selection after a list by @nishatjillani (credited in the app; our own meanings and forms). Levels come from the A1–B1 word books where listed, otherwise estimated: needs a teacher spot check. 160 tests.
- 23 Dec (evening): **Highlighter** in 2.0 Lesen and Hören (it was missing; only 1.x had it). `src/components/Marker.tsx` (v2): pen in the top bar, tap or swipe words, never picks an answer; store key `hl` (task -> zone -> word numbers, this device only, cleared by "Nochmal üben"). **Evidence:** all 28 own sets now have the proof sentence for tasks 1-12 and 27-30 (448, chosen by reading each text), stored as `EV` in `src/sets/sNN.json`; `build_sets.py` stops if one is missing or not in the text; the daily routine must fill `EV` (DAILY.md). Typo in set 29 T5 fixed, set 29 synced to 2.0. Canvas row 19. 152 tests pass.
- 23 Dec: 2.0 **Tipps & Tricks** (`/bibliothek/tipps/`, canvas row 18). Five pattern lessons with quizzes: 16 prefixes (from JH's video, scanned every 2 s; own sentences, credit line in the app, no pictures taken), articles by ending, long words, verb position, small trap words. **To add a tip: add one object to `TIPPS` in `src/lib/tipps.ts` (v2 repo)**; list, page, quiz and score follow. Scores `T-<id>` and `T-<id>-<group>`. "Meine Tipps": learner's own words/sentences/tricks, store key `tips`, synced, delete with undo.
- 23 Dec: **UX audit** with 3 assumed personas (first exam, busy, repeats one module) and a test script for 2-3 learners: https://claude.ai/artifact/JvKKh4EZpnCSSPDEWBpFkg . Fixed: onboarding said Hören/Schreiben/Sprechen were still to come; day keys used UTC, so practice before 6 am Dhaka counted for the day before (now `dayKey()` in dates.ts). Next, waiting for test feedback: (3) minutes per day is saved but unused, (4) choose modules, (5) no preset exam date/centre, (6) English lines on Heute, Lernpfad, Prüfungen, modules, (7) setup button cut off at 360x740. Canvas: wrong counts and old menu links corrected. 146 tests pass.
- Wireframes: links of all current boards now lead to current screens; Lernpfad boards no longer show locks. Still missing on the canvas: phone versions of Heute v3 (daily plan, format grid) and of the module page, plus Fehlerheft and Redemittel.
- Daily job: set 28 again reached only 1.x on 22 Dec; synced to 2.0 by hand (28 sets). So placement.json was not the only cause. Proposed fix, waiting for JH's yes: a GitHub Action in the 2.0 repo that runs scripts/sync-from-v1.sh once or twice a day.

## Plan: pictures on words (30 Dec; pilot built 31 Dec)

Source: the three Wortschatz books (A1 580, A2 781, B1 687 words), vector drawings, three scenes per word. The books are JH's own (designed with Claude), so the art is free to use.

1. Cut one scene per word (crop by page position, export SVG or WebP, about 10–20 KB each), name by word, keep in `public/pictures/`, lazy load.
2. Pilot: 100 A1 words. Check size, readability on phone, that picture matches meaning.
3. Show on: word detail popup, 10 Wörter cards, Karteikarten (picture as prompt), Verben details.
4. Alt text = the example sentence. No picture = the card looks as today.
5. Then A2, B1. Words without art get new drawings later in the same style.

**Pilot, 31 Dec (live):** 100 A1 words, all three scenes, `public/pictures/*.webp` (2 MB) + `data/pictures.json`, cut with `python3 -I scripts/pictures.py <book.pdf> <total>` (v2 repo; it adds words until the number is reached). Component `WordPicture`: word popup, 10 Wörter, Karteikarten (after turning), Verben. Canvas row 24. 162 tests. Note: 10 Wörter starts with B1 words, so pilot pictures rarely appear there until A2/B1 are cut. Next: JH checks on phone, then all A1, A2, B1.

## Visual direction for Heute (2 Jan 2027, waiting for JH's pick)

Canvas row 25, same content and sample data in all three:
- **A Prüfungsbogen** (`Heute-A-HF`): exam sheet, white/black/highlighter, Newsreader + Inter. Closest to the current app.
- **B Fahrplan** (`Heute-B-HF`): the day as a train line to the exam, night blue #14235C + orange #FF6A1F, Barlow.
- **C Bilderbuch** (`Heute-C-HF`): JH's book drawings, navy #17395C + pastels, Nunito. Needs pictures for more words.

Next after the pick: design system (colour, type, components, dark mode), then Figma screens, then the app.

## Final UI, direction B "one line to the exam" (2 Jan 2027, designed, not built)

JH asked for a rethink with user-friendliness first. Canvas row 26, files `UI-1-Heute` … `UI-6-Warum` (generator kept outside the repo). Replaces the A/B/C pick unless JH says otherwise.
- **Rules:** yellow #FFD84A = "look here" only (current stop, marked text). Navy #14235C for text and actions. One colour + letter per module: L #2459C4, H #0B7A5E, Sch #B8430B, Sp #9B2387. Barlow / Barlow Semi Condensed. One main button per screen. English under German.
- **Heute:** time choice 5/15/30 min changes the stops (uses the minutes setting, unused so far); the day is a line that ends at the exam.
- **Lernpfad:** net of four lines (Stufen: Tricks, Teile, Mit Uhr, Probe) meeting at B1.
- **Lesen:** question docked under the text, which scrolls behind it; numbers are tappable stops.
- **Worthilfe:** bottom sheet with word building, example, "Merken" (adds to flashcards).
- **Ergebnis / Warum:** what the score means, strength by question type, then text and answer side by side.
- **New content needed:** word parts for compounds, a "why" per question, question type (topic/detail). Evidence text exists for most Lesen items.
- **Plan:** live app stays as is until JH's exam (15–25 Jan); then user test, design system in code, rollout by section, Figma last. Open: desktop, dark mode, Hören, Schreiben, Sprechen screens.
