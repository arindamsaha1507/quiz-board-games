# Integration and technical architecture

## Source systems and ownership

- Existing authoring code: `arindamsaha1507/quizzing-platform`.
- Existing hosted UI: `https://aph-quizzing-platform.streamlit.app/`.
- Existing quiz storage: Atlas cluster **APH**, database `platform`, collections `quizzes` (drafts), `revisions` (published snapshots), `sessions`, `events`; media via GridFS `quiz_media`.
- Proposed new game application: this repository, `quiz-board-games`.
- Proposed game persistence: separate database `board_games` or clearly namespaced collections; don't alter existing Quizzingo collections.

```mermaid
flowchart TB
  ST[Quizzingo Studio / Streamlit] --> Q[(Atlas: platform)]
  Q -->|read published revisions| AD[Quiz adapter / controlled service]
  UI[React browser clients] <-->|HTTPS + WebSockets| GS[FastAPI multiplayer server]
  GS --> AD
  GS <--> BG[(Atlas: board_games)]
```

## Responsibilities

| Component | Owns |
| --- | --- |
| Quizzingo Studio | Draft creation, question types, media, publishing |
| Quiz adapter | Published revision loading, eligibility checks, stage/reward interpretation, answer normalization |
| FastAPI server | Room membership, clocks, dice, turn rules, card economy, answer adjudication, game lifecycle |
| React client | Responsive board, clue presentation, player interactions, animation |
| Game database | Rooms, participants, settings, event history, reconnect state, scoreboard, private hands |

**Important:** Reuse question-format specifications and stable published documents, but do not directly reuse the existing host-led quiz-event reducer for Ludo turns. Board-game rules need their own deterministic state machine. Shared code should be extracted only after testing dependency boundaries.

## Initial quiz adapter contract (proposal)

`list_published_packs()` returns safe metadata (quiz ID, revision ID, title, number of eligible questions).  
`build_pack_snapshot(revision_id, policy)` returns server-only immutable question snapshots and public media references.  
`get_player_stage(question_id, stage)` returns only the clue stage and renderable public assets.  
`grade_submission(question_id, answer)` returns a trusted outcome; it does not expose the hidden answer to clients.  
`reveal_answer(question_id)` executes only after question completion.

Known fields in the existing published documents include: `document.title`, `document.quizFormat`, `document.questions[]`, per-question `id`, `format`, `answer`, `acceptedAnswers`, and `clues`. Format-specific structures differ. Map each supported format explicitly, don't assume all questions have generic plain-text stages.

### MVP question eligibility

Start with clear text answers and reliably renderable multi-clue questions; explicitly audit `ladders`, `wordle`, `stringTheory`, `connection`, and `mediaClues` behavior. Handle one-stage questions separately. Defer formats requiring complex structured grading (e.g. ordered choices), map interactions, or expert subjective judging until adapters exist.

## Real-time state model

Suggested server-authoritative phases:

`LOBBY → LUDO → QUIZ → SHOP → LUDO → ... → FINISHED`

All actions carry `game_id`, `player_id`, `expected_version` and unique `action_id`. The server checks authentication, phase, order, action legality and idempotency; it appends an event and advances state atomically.

Server messages should be **player-specific projections** of the game state. Never broadcast raw storage documents: they may contain answers, private hands, secret quiz responses or internal fields. Expose wallet totals and hand *counts* to opponents, but actual cards only to their owners.

Use server-side timers for quiz clue stages; don't trust browser clocks to award coins. Use room codes with adequate entropy and player reconnect tokens; protect against guessing, replay attacks, and impersonation.

## Storage proposal

A conservative initial model:

- `rooms`: room code hash, host, creation/expiry, game mode, players, privacy settings.
- `games`: current phase, board positions, turn counters, balances, card hands, quiz pack reference/snapshot ID, state version.
- `game_events`: action ID, actor, timestamp, event type, public payload, encrypted/private payload if applicable.
- `quiz_attempts`: per-player per-question normalized answer, stage, grade, award status (access restricted).
- `question_pack_snapshots`: immutable revision IDs, chosen question IDs, server-only answer data; exclude unused questions.

Design indexes for unique room code, per-game event ordering and idempotent `(game_id, action_id)` constraints. Add TTL only to disposable lobby/ephemeral data, not completed games users expect to resume.

## Hosting and security

- Static frontend can be hosted separately at low or zero idle cost.
- FastAPI service can scale to zero; allow for cold-start latency and reconnect retries.
- MongoDB Atlas already exists; verify quota, billing tier, access controls and data isolation before relying on it for additional gameplay traffic.
- Scale-to-zero must not be defeated by permanently open WebSocket connections or always-on polling; server should close idle rooms and persist state.
- Use service credentials scoped **read-only** to published Quizzingo data and **read/write only** to new game storage. Never distribute DB credentials to browser clients.
- Keep environment variables and secrets out of git; use TLS/HTTPS. Limit CORS origins, prevent mass room enumeration and rate-limit answer submissions.
- Consider whether Streamlit's existing GridFS/media handling can be reused through secure read endpoints; private answers must not be embedded in public media metadata.

## Integration milestones

1. Inspect existing format definitions and 2–3 published questions per candidate style.
2. Build **read-only** adapter with a fixture-backed test harness.
3. Create a standalone deterministic Ludo rules engine and test ordinary movement.
4. Build multiplayer server with private projections and reconnection.
5. Add quiz phases, correct-answer checks and coin grants.
6. Add card transactions, timing windows and card effects.
7. Deploy test rooms; measure startup behavior and usage.

No underlying app or database schema has been modified by this document.
