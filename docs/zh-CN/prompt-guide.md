# Kimi K3.2 Flash 提示词写法：如何为视频提示 K3.2 Flash

[English](../prompt-guide.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

Kimi K3.2 Flash 不直接输出视频。它写代码——一个 HTML 页面，这里的例子用的是 Three.js——作者再把页面播放过程录下来。模型于 2026 年 12 月 22 日发布。

这份指南随合集一起生长。发布时，[合集][collection]里的 19 条视频中只有 2 条附带了发在 X 上的提示词，所以下面的写法只覆盖这两条帖子能支撑的内容。随着更多作者公开提示词，这里会增加更多写法；没有帖子支撑的内容不会提前写进来。

## 1. 说清渲染方式、画面风格和交付物

[@berryxia][berryxia] 用一句话交代了三件事，全部交给模型完成：

> 使用threejs 绘制一个写实版的鹈鹕骑车，逼真还原写实的风格制作，最后剪辑一个视频交付给我。

- **渲染方式：**"threejs"——页面是一个 Three.js 场景。
- **画面风格：**"写实版" / "写实的风格"——写实，说了两遍。
- **交付物：**"最后剪辑一个视频交付给我"——要的是剪辑好的视频，不只是页面。

作者的结论："讲真！！Kimi K3.2-flash 鹈鹕骑车写实版还超出我的预期了！"

## 2. 用一句话给出需求，再拿它和对手同场跑一次

[@vib3coded][vib3coded] 把对比本身当成了帖子的重点：同一需求、两个模型，时间和花费都写了出来。

> How close is Kimi K3.2 Flash to Astra 6.3?
>
> Same prompt. A voxel world inspired by Greek mythology inside a glass bottle
>
> Kimi K3.2 Flash - 27 minutes and $0.97
> GPT-6.3 Astra - 16 minutes and $4.32
>
> Which one did it better?

- **需求只有一句话：**"A voxel world inspired by Greek mythology inside a glass bottle"（一只装在玻璃瓶里的、取材希腊神话的体素世界）——整个任务，没有别的参数。
- **证据是对比：**同一提示词跑在两个模型上，Kimi K3.2 Flash 用 27 分钟、$0.97，GPT-6.3 Astra 用 16 分钟、$4.32。效果好坏由作者交给观众判断。
- **在竞技场里复现：**把同一提示词放进 [Lab 文本竞技场][arena]，同时选中两个模型，每个结果都会显示自己的花费和耗时。Kimi K3.2 Flash 在 SandBase 上的模型 ID 是 `moonshotai/kimi-k3.2-flash`（[模型页][model]）。

## 可以直接用的提示词

```text
把 [主题] 做成一个从磁盘直接打开就能跑的独立 HTML 文件。

画面：[风格，例如 写实 / low-poly / 电影感]，[氛围、光照、配色]。
需求：[一句话写清整个任务，例如 一只装在玻璃瓶里的、取材希腊神话的体素世界]。
运动：[什么在动、怎么动]。加载后自动播放 [10] 秒的镜头运动，然后循环。
交互：[拖拽 = …，滚轮 = …，点击 = …，按键 = …]。
交付物：[只要页面，或者由它剪辑出的视频]。

技术：
- 用 CDN import map 以 ES module 引入 Three.js，不要其他库。
- 不要外部图片、字体、音频：贴图用代码生成，声音用 Web Audio。
- 铺满视口、不出现滚动条、笔记本上 60 fps。
- 完成前自检：页面加载零 console 错误，每个操作都可用。
- 只返回完整的 HTML，从 <!DOCTYPE html> 到 </html>，不要省略。
```

可以到 [Lab 文本竞技场][arena] 里，把这段同时跑在 K3.2 Flash 和其他模型上对比；用 API 的方式见[教程](tutorial.md)。

## 参数与预算

- **输出预算。** README 里的 curl 示例给的是 128000 `max_tokens`；本列表所依据的模型数据没有报告单独的输出上限。
- **耗时。** 一位创作者的同提示词运行用了 27 分钟（[@vib3coded][vib3coded]）；同一提示词下的对手用了 16 分钟。
- **花费。** 标价每百万输入 token $0.30、每百万输出 token $1.20，缓存读取按输入价的 0.02 倍计费。唯一有记录的一次运行花费 $0.97（[@vib3coded][vib3coded]）。作者的对比花费见[模型对比](model-comparison.md)。

---

引文均为短摘录并注明作者，完整提示词和视频请点链接。中文原文的翻译为我们所做。

[collection]: https://www.sandbase.ai/lab/ai-videos/kimi-k3-2-flash?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[model]: https://www.sandbase.ai/model/moonshotai/kimi-k3.2-flash?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[arena]: https://www.sandbase.ai/arena/text?models=moonshotai%2Fkimi-k3.2-flash&utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[berryxia]: https://x.com/berryxia/status/2135311056247628220
[vib3coded]: https://x.com/vib3coded/status/2135306925256622323
