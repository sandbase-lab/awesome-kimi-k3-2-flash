# Kimi K3.2 Flash prompt guide: how to prompt K3.2 Flash for video

English · [简体中文](zh-CN/prompt-guide.md) · [← Back to the collection](../README.md)

Kimi K3.2 Flash doesn't output video. It writes code — an HTML page, in the examples here with Three.js — and the creator records that page playing. The model was announced on December 22, 2026.

This guide grows with the collection. At launch only two of the 19 videos in the [collection][collection] came with a prompt shared on X, so the patterns below cover only what those two posts support. As more creators share prompts, more patterns get added here; nothing is written ahead of the posts that would back it.

## 1. Name the renderer, the look and the deliverable

[@berryxia][berryxia] put three decisions in one sentence and let the model carry all of them:

> 使用threejs 绘制一个写实版的鹈鹕骑车，逼真还原写实的风格制作，最后剪辑一个视频交付给我。

"Use Three.js to draw a realistic pelican riding a bicycle, faithfully reproduce a realistic style, and finally edit a video and deliver it to me." (translated)

- **The renderer:** "threejs" — the page is a Three.js scene.
- **The look:** "写实版" / "写实的风格" — realistic, said twice.
- **The deliverable:** "最后剪辑一个视频交付给我" — an edited video, not just a page.

The creator's verdict: "讲真！！Kimi K3.2-flash 鹈鹕骑车写实版还超出我的预期了！" — "Honestly!! The realistic pelican-riding-a-bicycle version from Kimi K3.2-flash exceeded my expectations!" (translated)

## 2. Give the brief in one sentence, then run it against a rival

[@vib3coded][vib3coded] made the comparison the point of the post: one brief, two models, time and cost written down.

> How close is Kimi K3.2 Flash to Astra 6.3?
>
> Same prompt. A voxel world inspired by Greek mythology inside a glass bottle
>
> Kimi K3.2 Flash - 27 minutes and $0.97
> GPT-6.3 Astra - 16 minutes and $4.32
>
> Which one did it better?

- **The brief is one sentence:** "A voxel world inspired by Greek mythology inside a glass bottle" — the whole task, no parameters.
- **The evidence is the comparison:** same prompt on both models, 27 minutes and $0.97 for Kimi K3.2 Flash against 16 minutes and $4.32 for GPT-6.3 Astra. The creator leaves the quality verdict to viewers.
- **Repeat it in the arena:** put the same prompt in the [Lab text arena][arena] with both models selected; each result shows its own cost and time. Kimi K3.2 Flash is `moonshotai/kimi-k3.2-flash` on SandBase ([model page][model]).

## A prompt to start from

```text
Build [subject] as ONE self-contained HTML file that opens directly from disk.

Look: [style, e.g. realistic / low-poly / cinematic], [mood, lighting, palette].
Brief: [the whole task in one sentence, e.g. a voxel world inspired by Greek mythology inside a glass bottle].
Motion: [what moves and how]. Autoplay a [10]-second camera move on load, then loop.
Interaction: [drag = …, scroll = …, click = …, keys = …].
Deliverable: [the page alone, or a video you edit from it].

Technical:
- Use Three.js as an ES module from a CDN import map. No other libraries.
- No external images, fonts or audio: generate textures in code, sound with Web Audio.
- Fill the viewport, no scrolling, 60 fps on a laptop.
- Before you finish, check that the page loads with zero console errors and that every control works.
- Return only the complete HTML, from <!DOCTYPE html> to </html>. Do not abbreviate.
```

Try it on the [Lab text arena][arena] to run it on K3.2 Flash and other models side by side, or with the API in the [tutorial](tutorial.md).

## Settings and budget

- **Output budget.** The README's curl example asks for 128,000 `max_tokens`; the model data this list was built from reports no separate output cap.
- **Time.** One creator's same-prompt run took 27 minutes ([@vib3coded][vib3coded]); the rival on the same prompt took 16.
- **Cost.** The list price is $0.30 per million input tokens and $1.20 per million output tokens, and cache reads bill at 0.02× the input rate. The one reported run cost $0.97 ([@vib3coded][vib3coded]). What creators paid in comparison: [model comparison](model-comparison.md).

---

Quotes are short excerpts credited to their authors; follow the links for full prompts and videos. Translations from Chinese are ours.

[collection]: https://www.sandbase.ai/lab/ai-videos/kimi-k3-2-flash?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[model]: https://www.sandbase.ai/model/moonshotai/kimi-k3.2-flash?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[arena]: https://www.sandbase.ai/arena/text?models=moonshotai%2Fkimi-k3.2-flash&utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[berryxia]: https://x.com/berryxia/status/2135311056247628220
[vib3coded]: https://x.com/vib3coded/status/2135306925256622323
