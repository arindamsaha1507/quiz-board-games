# Quiz Board Games

A planned family of multiplayer, quiz-powered board games built around the existing **Quizzingo** question-authoring platform.

**Status:** Design and planning (15 December 2026). This repository does not yet implement a playable game.

## The idea

**Knowledge earns power. Strategy determines when to spend it. The underlying board game remains recognizable.**

We will prototype **Quiz Ludo** first, followed by **Quiz Cipher** (a Codenames-inspired *working concept*) and **Quiz Gambit** (a chess variant).

| Mode | Quiz powers change… | Status |
| --- | --- | --- |
| Quiz Ludo | Luck, movement, capture and defense | First prototype |
| Quiz Cipher | Information and clue/guess permissions | Future exploration |
| Quiz Gambit | Chess movement and tactics | Future exploration |

## How a Quiz Ludo session works

1. Players join a shared room using a link or room code (2–4 players initially).
2. Each player completes five ordinary Ludo turns; bonus rolls are part of a turn.
3. Everyone answers three quiz questions simultaneously. Earlier correct responses to progressive clues earn more coins.
4. Players use coins to buy single-use power cards from a public catalogue. Purchases and hands are secret; coin balances and hand sizes are visible.
5. Ludo resumes. First to bring all four pieces home wins.

All numbers and costs are **initial playtesting assumptions**, not settled rules. See [game design](docs/quiz-ludo.md).

## Reuse instead of rebuilding

**Quizzingo Studio** remains the authoring and traditional host-led quiz application: [source](https://github.com/arindamsaha1507/quizzing-platform) · [hosted Streamlit version](https://aph-quizzing-platform.streamlit.app/).

The board-games project will consume *published, versioned* Quizzingo question content through a deliberately small, access-controlled adapter. It will not write into the existing quizzes, published revisions, events or sessions while implementing the first prototype.

Read the [architecture](docs/architecture.md) and the [existing MongoDB inventory](docs/current-data-inventory.md).

## Proposed stack

- Web client: React + TypeScript; responsive SVG-based Ludo board.
- Multiplayer/game server: Python + FastAPI with WebSockets.
- Quiz integration: small Python adapter around existing Quizzingo published documents and question-format definitions.
- Storage: existing MongoDB Atlas infrastructure, in **separate board-game collections/database**.
- Hosting: a scale-to-zero application server plus low-cost/free static frontend hosting, within provider limits. No always-running machine required for a small hobby deployment.

These are design choices to validate, not implemented infrastructure.

## Read the design

- [Quiz Ludo: rules, scoring, cards and fairness](docs/quiz-ludo.md)
- [Architecture, security, real-time synchronization and persistence](docs/architecture.md)
- [Current Quizzingo data inventory](docs/current-data-inventory.md)
- [Phased roadmap and outstanding decisions](docs/roadmap.md)

## Safety and boundaries

- No MongoDB passwords, connection strings with credentials, private answers or unpublished question bodies should be committed to this repo.
- Existing quiz data and original repository remain the source of truth.
- Users must not be sent hidden answers or other players' secret cards over WebSockets.
- Game-rule enforcement, dice rolls, coin awards, card costs and turn order must be validated **server-side**.

## Licensing note

The name **Quiz Cipher** denotes an original, Codenames-*inspired* design concept, not an affiliation with the Codenames trademark holder. Rules, names, artwork, and branding need an originality/IP review before any public release.

## Development

No runtime or build steps yet: this repository currently contains the initial design specification only.
