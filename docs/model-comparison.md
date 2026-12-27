# Kimi K3.2 Flash vs GPT-6.3 Astra and Kimi K3

English · [简体中文](zh-CN/model-comparison.md) · [← Back to the collection](../README.md)

Two kinds of evidence, kept apart:

1. **What we measured.** The Lab [Evals boards][evals] show Artificial Analysis data, and the Lab [Pelican Test][pelican] runs the same fixed prompt on every model and scores the result. Small samples, but the same conditions for everyone.
2. **What creators reported.** Head-to-heads posted on X with their own prompts, costs and times. Useful context, not verified by us.

Kimi K3.2 Flash was announced on December 22, 2026. This list mirrors the 19 videos in its Lab collection at launch; only two of them share their prompt on X. Both sides of this page are therefore thin, and it will be updated as the boards and the collection grow.

## What we measured: Lab Evals boards

**There is no Kimi K3.2 Flash row on any Lab Evals board.** The boards show an Artificial Analysis snapshot recorded in this list's sibling docs (2026-10-19, index v4.3, 705 models), which predates the model's release, so nothing on this page can place it against the frontier. The closest measured Kimi reference is the previous generation, Kimi K3, and the rival models are there too:

| Model (row on the board) | [Intelligence Index][b-intel] | [Coding][b-coding] | [Agentic][b-agentic] | [Output speed][b-speed] | [Cost per task][b-cost] |
|---|---|---|---|---|---|
| **Kimi K3.2 Flash** | **not on the board** | — | — | — | — |
| Kimi K3 (Max) (previous generation) | 43.6 (#45) | 76.2 (#20) | 50.0 (#22) | 42 tok/s (#337) | $2.00 (#159) |
| Claude Opus 5.5 (Max) | 57.6 (#1) | not on the board | not on the board | 98 tok/s (#187) | $5.98 (#188) |
| Gemini 4 Argon (High) | 52.6 (#9) | — | — | not on the board | $1.99 (#158) |
| GPT-6.1 Sol (Max) | 51.8 (#13) | — | — | 60 tok/s (#281) | $0.724 (#112) |
| DeepSeek V4.1 Flash 1017 (Max) | 45.1 (#36) | — | — | 230 tok/s (#33) | $0.262 (#74) |
| GLM-5.3 (Max) | 44.8 (#38) | 74.8 (#29) | 53.1 (#8) | 95 tok/s (#194) | $2.01 (#160) |
| Claude Haiku 5.5 (Max) | 43.4 (#46) | — | — | 232 tok/s (#31) | $0.213 (#67) |
| MiniMax-M3 | 29.2 (#130 of 695) | 58.6 (#86 of 258) | 29.5 (#64 of 167) | 122 tok/s (#136 of 371) | $0.508 (#99 of 190) |

The rival in the one creator comparison, GPT-6.3 Astra, is not among the rows recorded from that snapshot; the GPT row shown is GPT-6.1 Sol.

What this says, and what it doesn't:

- **Nothing about K3.2 Flash's score.** The previous Kimi generation, Kimi K3, sits at 43.6 on the Intelligence Index — between GLM-5.3 (44.8) and Claude Haiku 5.5 (43.4), below DeepSeek V4.1 Flash 1017 (45.1), GPT-6.1 Sol (51.8), Gemini 4 Argon (52.6) and Claude Opus 5.5 (57.6). A new generation does not tell you where it lands; until Artificial Analysis measures it, every "beats Astra" claim on X is a creator's single run.
- **Kimi K3's cost per task was near the top of the field.** $2.00, close to Gemini 4 Argon ($1.99) and GLM-5.3 ($2.01), about 7.6 times DeepSeek V4.1 Flash 1017 ($0.262) and well below Claude Opus 5.5 ($5.98). That is Kimi K3's row, not K3.2 Flash's; the list price of K3.2 Flash on SandBase is $0.30 per million input tokens and $1.20 per million output tokens, with cache reads at 0.02× the input rate.
- **Few coding and agentic rows.** Among the recorded rows, only Kimi K3, GLM-5.3 and MiniMax-M3 have coding and agentic scores, so agent-style results have to come from creator runs.

## What we measured: Lab Pelican Test

The [Pelican Test][pelican] asks each model for an SVG of a pelican riding a bicycle, once static and once animated (wheels spin, legs pedal, CSS/SMIL only). The page is rendered to PNG and scored 0 to 5 by an LLM judge on four questions: recognizable, actually riding, a bike that works, looks good. Cost is the real billed amount on SandBase.

**There is no Kimi K3.2 Flash row on the Pelican leaderboard yet.** Leaderboard rows recorded from the [live leaderboard][pelican] on 2026-10-20 (22 models, 128 results):

| Rank | Model | Results | Score | Renders | Animation moves | Avg cost |
|---|---|---|---|---|---|---|
| 1 | openai/gpt-6.1-sol | 6 | 3.79 | 100% | 100% | $0.026 |
| 2 | google/gemini-4-argon | 4 | 3.75 | 100% | 100% | $0.150 |
| 4 | anthropic/claude-opus-5.5 | 6 | 3.46 | 100% | 100% | $0.223 |
| 5 | deepseek/deepseek-v4.1-flash | 6 | 3.44 | 100% | 100% | $0.017 |
| 6 | anthropic/claude-haiku-5.5 | — | 3.25 | 100% | 100% | — |
| 6 | openai/gpt-6-luna | 2 | 3.25 | 100% | 100% | $0.006 |
| 9 | moonshotai/kimi-k3 | — | 3.21 | — | — | — |
| 19 | minimax/minimax-m3 | — | 2.50 | — | — | — |

What this says:

- **The previous Kimi generation sits mid-table.** moonshotai/kimi-k3 scored 3.21 at rank 9 — below GPT-6.1 Sol (3.79), Gemini 4 Argon (3.75), Claude Opus 5.5 (3.46), DeepSeek V4.1 Flash 1017 (3.44) and the two 3.25 rows, above MiniMax-M3 (2.50). There is no result row for K3.2 Flash, so there is no measured pelican score to quote for it.
- **A creator's realistic pelican is not this test.** [@berryxia][berryxia]'s pelican is a Three.js scene in a realistic style, not the Pelican Test's static and animated SVG; it is not a score and is not counted here.
- **Sample size.** This is a snapshot from 2026-10-20 and says nothing about K3.2 Flash. [Run it yourself][pelican-run] to add a row.

## What creators reported

Same-prompt comparisons posted on X. Numbers are as the creator stated them: different tools, different settings, often one run. Click through to watch both results. Two posts in the collection share a prompt; one of them is a head-to-head.

| Creator | Task | Kimi K3.2 Flash | Rival | Creator's verdict |
|---|---|---|---|---|
| [@vib3coded][vib3coded] | Voxel world inspired by Greek mythology inside a glass bottle, same prompt | 27 minutes, $0.97 | GPT-6.3 Astra: 16 minutes, $4.32 | "Which one did it better?" |
| [@berryxia][berryxia] | Realistic pelican riding a bicycle, Three.js | No cost stated | — | "讲真！！Kimi K3.2-flash 鹈鹕骑车写实版还超出我的预期了！" |

Solo runs and notes:

- [@berryxia][berryxia]'s prompt names Three.js, a realistic style and an edited video as the deliverable. The creator's verdict above translates as: "Honestly!! The realistic pelican-riding-a-bicycle version from Kimi K3.2-flash exceeded my expectations!"

The pattern across the one head-to-head: on cost K3.2 Flash came in at $0.97 against $4.32 for GPT-6.3 Astra — less than a quarter of the price — but it took 27 minutes against 16. On quality the creator left the verdict to viewers. One run is not a result; see below.

## Rerun before you trust a comparison

Results move with the setup. Run the prompt yourself: paste it into the [Lab text arena][arena] with two or three models selected, or see the [tutorial](tutorial.md). Neither of the two creator posts here states its settings, so treat $0.97 and 27 minutes as one run.

## More measurements

- [Lab Evals boards][evals] — Artificial Analysis data; the snapshot recorded in this list's sibling docs is 2026-10-19. Search for "Kimi" to see the absence yourself.
- [Lab Pelican Test][pelican] — same prompt on every model, scored the same way, with the drawings on screen.
- [All AI video collections on SandBase Lab][collections] — the same list for other models, including [MiniMax M3.1 Flash][minimax-repo], whose comparison doc recorded the 2026-10-19 and 2026-10-20 snapshot quoted above.

---

Lab data: [Evals boards][evals] (Artificial Analysis, snapshot 2026-10-19) and [Pelican Test][pelican] (read 2026-10-20), as recorded in the sibling list's docs. Creator data: their posts, linked; not independently verified.

[evals]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[b-intel]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash&utm_content=intelligence
[b-coding]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash&utm_content=coding
[b-agentic]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash&utm_content=agentic
[b-speed]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash&utm_content=speed
[b-cost]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash&utm_content=cost
[pelican]: https://www.sandbase.ai/arena/pelican-test?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[pelican-run]: https://www.sandbase.ai/arena/pelican-test?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash&utm_content=run
[arena]: https://www.sandbase.ai/arena/text?models=moonshotai%2Fkimi-k3.2-flash&utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[collections]: https://www.sandbase.ai/lab/ai-videos?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[minimax-repo]: https://github.com/sandbase-lab/awesome-minimax-m3-1-flash
[vib3coded]: https://x.com/vib3coded/status/2135306925256622323
[berryxia]: https://x.com/berryxia/status/2135311056247628220
