# Quizzingo MongoDB inventory — read-only inspection

**Inspected:** 15 December 2026 via MongoDB Atlas plugin. **This is a point-in-time snapshot, not a live dashboard.** No records were changed.

## Connection and databases

- Atlas project: **Quizzing**
- Cluster: **APH**, free tier at inspection.
- Existing app database: `platform`.
- Also present: `question-bank` (empty `questions` collection) and `book_club` (unrelated, left untouched).

## Current app collections and counts

| Collection | Documents | Interpretation |
| --- | ---: | --- |
| `platform.quizzes` | 20 | Quiz drafts |
| `platform.revisions` | 9 | Published snapshots/revisions |
| `platform.sessions` | 8 | Saved game sessions |
| `question-bank.questions` | 0 | No documents yet |

Additional `platform` collections: `events`, `quiz_media.files`, `quiz_media.chunks`.

Published revision titles observed: **Forbidden Quizzingo**, **Trial**, **Bollywood** (three revisions), **Place Quiz** (four revisions).

Other draft titles observed include **Another Bingo**, **Bolly Radha Bolly**, and **POP-CULTURE**. Drafts can be incomplete and should not be made available to game clients without publishing.

## Question format distribution across published revisions

These are **entries across all revisions**, not de-duplicated unique questions. Repeated revisions inflate totals.

| Format ID | Entries |
| --- | ---: |
| `ladders` | 34 |
| `grills` | 27 |
| `countryFlag` | 16 |
| `picture` | 15 |
| `missingLink` | 15 |
| `shortQuestion` | 13 |
| `orderedChoices` | 10 |
| `stateGrills` | 10 |
| `directions` | 10 |
| `wordle` | 4 |
| `stringTheory` | 4 |
| `connection` | 1 |
| `mediaClues` | 1 |
| **Total** | **160** |

## Schema observations

Drafts and published revisions store a nested `document` with a `questions` array. Observed question fields include:

```text
id
format
formatVersion
answer
acceptedAnswers
clues
[format-specific metadata, media, etc.]
```

Published revisions carry `quiz_id`, `number`, `published_at`; some formats store media/visual structures beyond generic text clues. The existence of `acceptedAnswers` does **not** establish that automated answer grading currently exists. Reuse must be validated against the source code.

## Implications

- Prioritize **published revisions** as reusable, immutable snapshots.
- Build a compatibility report per question format to determine if it is suitable for simultaneous player-facing quizzes and automatic grading.
- Keep answers on the server; published documents are **not** safe to send wholesale to clients.
- The existing `question-bank` database is empty and should **not** be silently populated or treated as the source of truth.
- Add a separate games database or collections for board-game sessions; don't mix them with Quizzingo's current host-led `sessions`/`events`.
- Do not commit real private question bodies, correct answers, credentials or connection secrets to this public-facing design repository.
