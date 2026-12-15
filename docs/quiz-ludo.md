# Quiz Ludo — initial product and rules specification

**Status:** Proposed MVP rules; all parameters subject to tests with real players.

## Design goals

- Make ordinary Ludo fully playable even for weak quizzers.
- Let quiz knowledge create meaningful, but bounded, strategic advantages.
- Keep turns fast and surprises understandable.
- Support casual private rooms for geographically separated friends, on mobile or desktop.

## Main play loop

```mermaid
flowchart LR
  A[Ludo: 5 turns each] --> B[Simultaneous quiz: 3 questions]
  B --> C[Coins awarded]
  C --> D[Shop: buy or save]
  D --> A
```

**Important cadence detail:** Count **five normal turn opportunities for each active player**, not five total dice rolls. Additional dice rolls due to a six do not increment the cadence counter. Resolve any pending movement/capture before starting the quiz phase. If a player disconnects, use a fair reconnect timer or host-controlled pause, not an automatic quiz skip.

## MVP settings

| Setting | Proposed default |
| --- | --- |
| Players | 2–4 |
| Pieces per player | 4 |
| Quiz interval | After 5 ordinary turns per player |
| Questions per quiz round | 3 |
| Clue rewards | 3 coins (first), 2 (second), 1 (third) |
| Wrong / timed-out answer | 0 coins; no penalty |
| Hand limit | 3 single-use cards |
| Usage limit | 1 card per player's ordinary turn |
| Shop | Shared public catalogue; private purchases |
| Coin wallet | Visible to all, carries forward |
| Hand size | Visible to all; card identity hidden |
| Winning | First player to finish all four pieces |

For single-stage question formats, show one question with a fixed provisional payout; **do not falsely pretend every question has three clues**. For MVP prefer three-stage formats with a deterministic answer.

### Quiz phase mechanics

- Server snapshots a question set from a specified *published revision* before the session; changing a draft later must not change an active game.
- All players see the same clues at the same time, delivered in numbered stages.
- On answering, a player locks in a submission for that question. If correct, award coins corresponding to the earliest clue stage at which their **valid correct** answer was submitted. If incorrect, a simple MVP option is to allow another attempt at a later clue stage (never retroactively award earlier-stage points). This retries policy is **not yet decided**.
- Question progression is timer-driven or host-controlled; the same policy applies to all players.
- Avoid sending the stored answer to player browsers until the round is over.
- Support explicit alternative answers, normalization and human dispute review. Automatic free-text validation is not guaranteed by the existence of `acceptedAnswers` in the schema.
- Do not apply the existing host-led Quizzingo point numbers as coins directly; use a game-mode reward mapping (3/2/1 initially).

### Shop and secret hands

- The catalogue and prices are visible to all.
- A player may buy cards with earned coins; purchases are private. Other players see only remaining coin balance and the number of cards held.
- Max three cards in hand; no debt and no overspending.
- The server atomically commits purchase, wallet debit and card ownership.
- Reveal a card when activated. Cards are consumed once the server accepts the action.
- Shop is a discrete phase between quiz and Ludo; whether mid-turn purchasing is allowed is deferred (default: **no**).

### Starter cards

| Card | Cost | Proposed behavior | Guardrail |
| --- | ---: | --- | --- |
| Reroll | 1 | Replace a rolled result with a fresh server roll | Replacement is mandatory; no endless chains |
| Modifier | 2 | Adjust a rolled result by +1 or −1 | End result 1–6; move must remain legal |
| Shield | 3 | Choose one piece to protect from capture until the owner's next turn | No protection against regular home-entry rules; duration shown |
| Split | 3 | Split current dice steps between two eligible pieces | Sum equals result; both sub-moves legal; no invented movement |
| Wild Dice | 5 | Declare a legal desired dice result instead of rolling | Once per turn; use before roll |
| Extra Turn | 5 | Receive one extra ordinary movement turn | Cannot be chained by another Extra Turn |

**Rule-resolution details still to decide:** How a natural six interacts with adjusted/wild rolls; whether a 6 is required to leave the yard; whether shield may be played reactively; whether split can affect entry/home lanes; exact safe squares; and card windows. Implement a single consistent Ludo ruleset before adding powers.

### Balance and abuse prevention

- Limit purchase holdings and card activations as above.
- A card must not cause an impossible move.
- Prefer server-side cryptographically secure dice outcomes; never trust client dice results.
- Consider coin caps, card cooldowns or stronger prices if skilled quizzers dominate.
- Public movement/event log includes card activations but not unseen cards.
- Measure game length, coin earnings, card purchase/use rates, resignations and win rates across different quiz strengths.

## Interfaces

1. Lobby: create/join room, name, lobby readiness, select published quiz or question pack.
2. Ludo board: responsive SVG, tap eligible token, dice control, turn indicator, wallet, hand, activity log.
3. Quiz overlay: same-stage synchronized clue reveal; clear submission and timer state.
4. Shop overlay: costs, available wallet, three-slot hand.
5. Results: winner and optional quiz/gameplay breakdown.

## Acceptance criteria for first playable test

- Four remote browsers maintain one authoritative state.
- Every legal Ludo action behaves correctly with **no** purchased cards.
- The game cycles to three quiz questions after five turns **per player**.
- Server independently checks answers and awards coins exactly once.
- Purchasing/using a card cannot create negative coins, duplicate effects or illegal positions.
- Player refresh/reconnect restores game state without exposing another hand.
- Completed game can be reviewed and cannot accept new moves.
