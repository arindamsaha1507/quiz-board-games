# Roadmap and decision register

This is an incremental build plan. **Nothing here is a claim of implemented software.**

## Phases

| Phase | Scope | Demo/exit criterion |
| --- | --- | --- |
| 0 — Design | Rules, architecture, Mongo inventory, questions for playtest | Design files reviewed |
| 1 — Ludo core | Board state, dice, legal movement, capture, home, safe squares | Local 2–4-player hot-seat Ludo works without quizzes |
| 2 — Multiplayer | Rooms, WebSockets, authoritative moves, reconnect | 4 separate browsers keep identical game state |
| 3 — Quiz adapter | Read-only published revision loader, format filtering, private answer grading | A test pack works with live/snapshot Quizzingo content |
| 4 — Quiz economy | Five-turn cadence, simultaneous questions, clue stages, coin awards | Reproducible quiz cycles with no double scoring |
| 5 — Cards | Public shop, private hand, six power effects, usage limits | Server prevents invalid card effects and overspending |
| 6 — Deployment | Server sleep/wake, database persistence, mobile polish | Private room works end-to-end on low-cost hosting |
| 7 — Playtest | Observe balance and pacing with quizzer friends | Iterate prices, interval, hints and timers from data |
| 8 — Quiz Cipher | Original word-grid team game, information powers | Independent prototype after Ludo stability |
| 9 — Quiz Gambit | Chess engine integration, transparent public powers | Prototype with formal move legality/anti-check rules |

## Open decisions (initial suggested defaults)

| Question | Starting decision | Validate |
| --- | --- | --- |
| How often is quiz time? | After 5 normal turns **per player** | Does this make games too slow? |
| How many questions? | 3 per round | Is 2 better for pacing? |
| Quiz scoring | 3/2/1 coins by first correct clue stage | Do coin earnings exceed shop spending? |
| Incorrect response | 0 coins | Allow a later-clue retry? |
| Cards public or secret? | Public catalogue, **secret purchases and hands**; visible wallet + hand count | Does surprise feel fair? |
| When can a card be used? | One per ordinary turn, at defined timing windows | Reactive shields? |
| Wild Dice and six | TBD | Can a chosen six exit yard / grant extra roll? |
| Rule variant | Standardized Ludo rules | Define safe cells, starting rolls, home entry and captures |
| Who grades subjective answers? | Exact/accepted/normalized matching first; host override later | Which formats need host intervention? |
| Quiz sourcing | Published revisions only | How are repeat questions avoided? |
| Guest entry | Anonymous room code + secure reconnect token | Should hosts have accounts? |
| Game duration | No hard limit initially | Do idle rooms need expiry? |
| Hosting | Static UI + scale-to-zero FastAPI | Measure cold start and websocket activity |
| GitHub visibility | User controls whether to make repository public | Avoid exposing quiz answers/secrets |

## First engineering tasks

1. Create a Python `ludo_rules` library with tests for movement, capture, safety and endgame.
2. Build a React mobile-first clickable board on top of those rules.
3. Audit `quizzing-platform` question-format definitions for stage rendering and answer validation.
4. Build a versioned read-only question adapter with no secrets in the frontend.
5. Add server event log, version checks and player-private projections.
6. Build and test a thin multiplayer vertical slice before making the shop elaborate.
7. Add telemetry limited to non-sensitive gameplay statistics for balancing.

## Non-goals for first release

- AI-generated quizzes, paid LLM use or AI grading.
- Mobile app-store distributions.
- Public matchmaking or player ranking.
- Expanding all thirteen Quizzingo formats into automatic multiplayer grading.
- Chess-rule changes or complex Codenames-inspired powers before Ludo's fundamentals work.
