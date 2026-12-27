# Kimi K3.2 Flash 对比 GPT-6.3 Astra 和 Kimi K3

[English](../model-comparison.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

两类证据，分开呈现：

1. **我们测到的。** Lab [Evals 榜单][evals] 展示 Artificial Analysis 的数据；Lab [Pelican Test][pelican] 用同一份固定提示词跑每个模型并给结果打分。样本不大，但所有人的条件一致。
2. **创作者报告的。** 发在 X 上的同提示词对比，附他们自己的花费和耗时。有参考价值，但我们没有验证。

Kimi K3.2 Flash 于 2026 年 12 月 22 日发布。本列表镜像其 Lab 合集发布时的 19 条视频，其中只有 2 条在 X 上公开了提示词。因此本页两侧的证据都很薄，会随着榜单和合集增长而更新。

## 我们测到的：Lab Evals 榜单

**五个语言模型榜单上都没有 Kimi K3.2 Flash 这一行。** 榜单展示的是本列表的同类文档所记录的 Artificial Analysis 快照（2026-10-19，指数版本 v4.3，705 个模型），早于该模型发布，所以本页没有任何数字能把它和前沿模型排在一起。目前最接近的 Kimi 实测参照是上一代 Kimi K3，对手模型也在榜上：

| 模型（榜单上的行） | [智能指数][b-intel] | [编码][b-coding] | [智能体][b-agentic] | [输出速度][b-speed] | [单任务成本][b-cost] |
|---|---|---|---|---|---|
| **Kimi K3.2 Flash** | **不在榜上** | — | — | — | — |
| Kimi K3 (Max)（上一代） | 43.6（第 45） | 76.2（第 20） | 50.0（第 22） | 42 tok/s（第 337） | $2.00（第 159） |
| Claude Opus 5.5 (Max) | 57.6（第 1） | 不在榜上 | 不在榜上 | 98 tok/s（第 187） | $5.98（第 188） |
| Gemini 4 Argon (High) | 52.6（第 9） | — | — | 不在榜上 | $1.99（第 158） |
| GPT-6.1 Sol (Max) | 51.8（第 13） | — | — | 60 tok/s（第 281） | $0.724（第 112） |
| DeepSeek V4.1 Flash 1017 (Max) | 45.1（第 36） | — | — | 230 tok/s（第 33） | $0.262（第 74） |
| GLM-5.3 (Max) | 44.8（第 38） | 74.8（第 29） | 53.1（第 8） | 95 tok/s（第 194） | $2.01（第 160） |
| Claude Haiku 5.5 (Max) | 43.4（第 46） | — | — | 232 tok/s（第 31） | $0.213（第 67） |
| MiniMax-M3 | 29.2（695 中第 130） | 58.6（258 中第 86） | 29.5（167 中第 64） | 122 tok/s（371 中第 136） | $0.508（190 中第 99） |

唯一一次创作者对比里的对手 GPT-6.3 Astra，不在这份快照记录的行里；表中的 GPT 行是 GPT-6.1 Sol。

这说明什么、不说明什么：

- **不能说明 K3.2 Flash 的分数。** 上一代 Kimi K3 的智能指数是 43.6——介于 GLM-5.3（44.8）和 Claude Haiku 5.5（43.4）之间，低于 DeepSeek V4.1 Flash 1017（45.1）、GPT-6.1 Sol（51.8）、Gemini 4 Argon（52.6）和 Claude Opus 5.5（57.6）。新一代模型落在哪里并不由此可知；在 Artificial Analysis 测到它之前，X 上每一条"打赢 Astra"都只是某位创作者的单次运行。
- **Kimi K3 的单任务成本在榜上偏高。** $2.00，接近 Gemini 4 Argon（$1.99）和 GLM-5.3（$2.01），约为 DeepSeek V4.1 Flash 1017（$0.262）的 7.6 倍，远低于 Claude Opus 5.5（$5.98）。这是 Kimi K3 的行，不是 K3.2 Flash 的；K3.2 Flash 在 SandBase 上的标价是每百万输入 token $0.30、每百万输出 token $1.20，缓存读取按输入价的 0.02 倍计费。
- **编码和智能体行很少。** 记录下来的行里，只有 Kimi K3、GLM-5.3 和 MiniMax-M3 有编码和智能体分数，所以智能体类结果只能来自创作者自己跑的。

## 我们测到的：Lab Pelican Test

[Pelican Test][pelican] 让每个模型画一只骑自行车的鹈鹕，一次静态、一次动画（轮子转、腿蹬踏板，只用 CSS/SMIL）。页面渲染成 PNG，由一个 LLM 裁判按四个问题打 0–5 分：能认出是鹈鹕、真的在骑、自行车结构成立、好看。成本是 SandBase 上的实际计费金额。

**Pelican 榜单上还没有 Kimi K3.2 Flash 这一行。** 2026-10-20 读取的[实时榜单][pelican]中记录的行（22 个模型、128 条结果）：

| 排名 | 模型 | 结果数 | 得分 | 成功渲染 | 动画有效 | 平均成本 |
|---|---|---|---|---|---|---|
| 1 | openai/gpt-6.1-sol | 6 | 3.79 | 100% | 100% | $0.026 |
| 2 | google/gemini-4-argon | 4 | 3.75 | 100% | 100% | $0.150 |
| 4 | anthropic/claude-opus-5.5 | 6 | 3.46 | 100% | 100% | $0.223 |
| 5 | deepseek/deepseek-v4.1-flash | 6 | 3.44 | 100% | 100% | $0.017 |
| 6 | anthropic/claude-haiku-5.5 | — | 3.25 | 100% | 100% | — |
| 6 | openai/gpt-6-luna | 2 | 3.25 | 100% | 100% | $0.006 |
| 9 | moonshotai/kimi-k3 | — | 3.21 | — | — | — |
| 19 | minimax/minimax-m3 | — | 2.50 | — | — | — |

这说明什么：

- **上一代 Kimi 排在中间。** moonshotai/kimi-k3 得 3.21 分、排第 9——低于 GPT-6.1 Sol（3.79）、Gemini 4 Argon（3.75）、Claude Opus 5.5（3.46）、DeepSeek V4.1 Flash 1017（3.44）和两个 3.25 分的行，高于 MiniMax-M3（2.50）。K3.2 Flash 没有结果行，所以没有可引用的实测鹈鹕分数。
- **创作者的写实鹈鹕不是这项测试。** [@berryxia][berryxia] 的鹈鹕是写实风格的 Three.js 场景，不是 Pelican Test 的静态与动画 SVG；它不是分数，也不计入这里。
- **样本量。** 这是 2026-10-20 的快照，与 K3.2 Flash 无关。[自己跑一次][pelican-run] 就能加一行。

## 创作者报告的

发在 X 上的同提示词对比。数字按创作者自述：工具不同、设置不同，往往只跑一次。点进链接可以两边一起看。合集里有两条帖子公开了提示词，其中一条是同提示词对比。

| 创作者 | 任务 | Kimi K3.2 Flash | 对手 | 创作者结论 |
|---|---|---|---|---|
| [@vib3coded][vib3coded] | 装在玻璃瓶里的希腊神话体素世界，同一提示词 | 27 分钟，$0.97 | GPT-6.3 Astra：16 分钟，$4.32 | "哪一个做得更好？" |
| [@berryxia][berryxia] | 写实鹈鹕骑车，Three.js | 未给出花费 | — | "讲真！！Kimi K3.2-flash 鹈鹕骑车写实版还超出我的预期了！" |

单项运行与备注：

- [@berryxia][berryxia] 的提示词点名了 Three.js、写实风格，以及剪辑好的视频作为交付物。作者的结论见上表。

唯一一次对比里看出的规律：花费上 K3.2 Flash 是 $0.97，GPT-6.3 Astra 是 $4.32——不到对手价格的四分之一——但耗时 27 分钟对 16 分钟。效果好坏由作者交给观众判断。一次运行不算结果；见下文。

## 重跑一次再相信对比

设置一变结果就变。自己跑一遍：把提示词粘到 [Lab 文本竞技场][arena]，选两三个模型；或者按[教程](tutorial.md)用 API。这里的两条创作者帖子都没有说明设置，所以把 $0.97 和 27 分钟当作一次运行来看。

## 更多实测

- [Lab Evals 榜单][evals]——Artificial Analysis 数据；本列表同类文档记录的快照为 2026-10-19。搜 "Kimi" 就能亲眼看到它不在榜上。
- [Lab Pelican Test][pelican]——同一提示词、同一评分方式，画作直接展示。
- [SandBase Lab 上的全部 AI 视频合集][collections]——其他模型的同类列表，包括 [MiniMax M3.1 Flash][minimax-repo]，其对比文档记录了上文引用的 2026-10-19 与 2026-10-20 快照。

---

Lab 数据：[Evals 榜单][evals]（Artificial Analysis，2026-10-19 快照）与 [Pelican Test][pelican]（2026-10-20 读取），取自同类列表的文档。创作者数据：他们本人的帖子，已附链接，未经我们独立验证。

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
