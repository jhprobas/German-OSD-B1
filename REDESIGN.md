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
3. Prüfung page: simpler set picker (grid/list on phone), one start button per module, results inside each module.
4. Desktop layout pass: consistent content widths, two-column where it helps (Wortschatz lesson list + word detail).
5. Polish: toasts cleared on navigation, empty states on Fortschritt, final phone and desktop check.

## Status log
- 14 Dec 2026: audit written. Phase 1 built.
- 14 Dec 2026: re-audit after phase 1 (phone 390 px, desktop 1280 px). New findings: Einstellungen rows broke one word per line on phone (span rule hit the word-tap spans); toast stayed visible across pages; Karteikarten had no active menu item.
- 14 Dec 2026: phase 2 built. Same five items on desktop and phone (Start, Prüfung, Wörter, Redemittel, Fortschritt). Karteikarten removed from the sidebar and counts as Wörter. Einstellungen: bottom of the sidebar on desktop, gear icon top right of every page on phone (hidden on exam task pages and on Einstellungen). Voice switch removed from Redemittel (kept on lesson and flashcard pages). Toast cleared on navigation. Einstellungen rows fixed on phone; summary text spacing fixed.
- Next: phase 3, Prüfung page.
