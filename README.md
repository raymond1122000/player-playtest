# Player Playtest

**An evidence-driven AI playtester for vibe-coded games.**

Player Playtest helps game developers discover whether a prototype is fun, where players may get stuck, and what to improve next. It guides an AI coding agent through real gameplay, contrasting strategies, a weighted scorecard, and a focused next-patch prompt.

## Install

Download the repository or clone it:

```bash
git clone https://github.com/raymond1122000/player-playtest.git
```

Import the **player-playtest** folder as an agent skill using your client's skill import feature, or place the folder containing `SKILL.md` and its accompanying files in the project's `.agents/skills/player-playtest/` directory for Codex. Keep the directory structure intact. Reopen or refresh your client's skill list if necessary. Other clients that support the Agent Skills format may use their own skills directory.

For clients using the community Skills CLI, you can also try:

```bash
npx skills add raymond1122000/player-playtest
```

Installation methods depend on the client and its version. The CLI installation has not been verified in this release.

## Try it

Provide the agent with a playable build, game project, or local preview URL and invoke the skill.

```text
Use $player-playtest to play my prototype.
Try two different strategies, give an honest scorecard,
and propose the highest-impact improvement with acceptance tests.
```

For a new build:

```text
Use $player-playtest to compare v0.5 and v0.6.
Replay the same encounter where possible and verify the intended fix.
```

中文範例：使用 player-playtest 試玩我的遊戲，從玩家角度誠實評分，找出三個最值得改善的問題，並給出可直接交給 Coding Agent 的修改指令。

## What you get

| Dimension | Weight |
|---|---:|
| Core loop | 30% |
| Player agency | 20% |
| Clarity | 15% |
| Pace | 15% |
| Feedback | 10% |
| Desire to keep playing | 10% |

- Evidence-linked scores based on actual play where available.
- A contrasting tactic or sequence to challenge the initial verdict.
- A prioritized list of issues, their player impact, and verifiable fixes.
- A paste-ready prompt for the next patch.
- Regression and replay checks when code changes are authorized.

The score helper requires Python 3 and has no third-party dependencies.

```bash
python3 scripts/score.py --loop --contrast 7 6 8 5 7 -
```

The flags indicate that a core loop and contrasting sequence were actually played. A dash means a dimension was not assessed.

## Requirements and limits

An agent with access to the game and suitable browser or interactive testing tools is required for hands-on play. Turn-based games may support a limited text-mode fallback. The skill withholds unsupported ratings and distinguishes observed gameplay from source inspection. AI playtests supplement real player testing and cannot establish audience retention, commercial success, or human consensus.

## Files

- `SKILL.md` — the main workflow and rating rules.
- `references/probes.md` — genre-specific testing ideas.
- `scripts/score.py` — weighted score and coverage calculation.
- `agents/openai.yaml` — optional skill metadata.

## License

MIT. See [LICENSE](LICENSE).
