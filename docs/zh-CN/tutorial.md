# Kimi K3.2 Flash 教程：从提示词到视频

[English](../tutorial.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

四步把提示词变成 MP4。K3.2 Flash 写网页，你来播放并录制。

## 1. 从喜欢的视频开始

在[合集](../../README.zh-CN.md)里点任意标题，进入它在 [SandBase Lab][lab] 的页面：视频、原帖，以及作者公开的提示词（如果有）。点 **复刻**，Lab 会打开文本竞技场，自动填好帖子内容并选中 Kimi K3.2 Flash。登录后运行，就能拿到 HTML，并带实时预览。

作者没有公开提示词？照[提示词写法](prompt-guide.md)自己写一条，里面有填空模板。

## 2. 用同一个提示词对比模型

在[文本竞技场][arena]里，在 K3.2 Flash 旁边再加一两个模型，跑一次。所有模型拿到同样的文字，每个结果都显示花费和耗时。发布当天的对比帖就是这样产出的：19 条视频里有 8 条属于测试对比分类，其中附了提示词的那条让 K3.2 Flash 对上了 GPT-6.3 Astra——27 分钟、$0.97 对 16 分钟、$4.32（[@vib3coded][vib3coded]）。这也是在你自己任务上验证[对比页](model-comparison.md)结论的最快方式。

## 3. 或者直接调用 API

Kimi K3.2 Flash 在 SandBase 上的模型 ID 是 `moonshotai/kimi-k3.2-flash`，兼容 OpenAI，于 2026 年 12 月 22 日发布。

1. 在[控制台][keys]创建 Key 并导出：`export SANDBASE_API_KEY=<your key>`
2. 把提示词保存为 `prompt.txt`。
3. 运行：

```bash
jq -n --rawfile prompt prompt.txt '{
  model: "moonshotai/kimi-k3.2-flash",
  max_tokens: 128000,
  messages: [{role: "user", content: $prompt}]
}' |
curl -sS --max-time 2700 https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- > response.json

jq -r '.choices[0].message.content' response.json | sed '/^```/d' > kimi.html
jq '.usage' response.json
```

- `max_tokens: 128000`：README 的示例给到 128000，避免较长的单文件页面被截断。本列表所依据的模型数据没有报告单独的输出上限。
- `--max-time 2700`：一位创作者的同提示词运行用了 27 分钟（[@vib3coded][vib3coded]），给到 45 分钟可以覆盖较长的页面。
- `sed '/^```/d'` 去掉模型可能加上的 Markdown 代码围栏。
- `usage` 显示计费的 token。输入每百万 token $0.30，输出每百万 token $1.20；缓存读取按输入价的 0.02 倍计费。价格见[模型页][model]。

用浏览器打开 `kimi.html`。如果一片空白，打开开发者工具：常见原因是被截断的文件（加大 `max_tokens`）或 CDN 没加载（要求所有资源内联）。

### 用 SandBase CLI

同一个调用也可以走 [SandBase CLI](https://www.npmjs.com/package/@sandbaseai/cli)，它同样读取 `SANDBASE_API_KEY`：

```bash
npx -y @sandbaseai/cli@latest inspect moonshotai/kimi-k3.2-flash   # 输入字段和价格，免费
jq -n --rawfile prompt prompt.txt '{max_tokens: 128000, messages: [{role: "user", content: $prompt}]}' > input.json
npx -y @sandbaseai/cli@latest run sandbase_moonshotai_kimi_k3_2_flash -f input.json --timeout 2700 -o result.json
```

`-o result.json` 保存响应；页面在 assistant 消息里，和 API 一样。

## 4. 把页面录成视频

大多数作者是直接录屏。想每次得到一样的片段，可以用 [`scripts/record.mjs`](../../scripts/record.mjs) 无头录制：

```bash
npm i -D playwright@1.56.1
npx playwright install chromium          # 或使用本机 Chrome：export RECORD_CHANNEL=chrome
node scripts/record.mjs kimi.html kimi.mp4 12 1920 1080   # 12 秒，1080p
```

它按你给的尺寸打开页面，录指定秒数，再用 ffmpeg 转成 H.264 MP4。想要干净的效果，就在提示词里要求自动镜头运动或定长循环（见[提示词写法](prompt-guide.md)），让整个画面不依赖鼠标。

想要声音？录制本身只有画面，音频在剪辑里加；如果你自己录页面，记得捕获标签页音频，而不是麦克风。

## 安全运行生成的代码

这段 HTML 是你没读过的代码。单文件页面从本地打开通常没问题，但它仍然可以加载脚本、发起网络请求。对于不完全信任的内容，或者要批量运行很多页面，请使用 [SandBase Sandbox][sandbox]：一个有时限、接触不到你的文件和 Key 的隔离环境。

## 分享

把视频发到 X，附上提示词并 @ Kimi K3.2 Flash。想被收录，就[提交给我们](https://github.com/sandbase-lab/awesome-kimi-k3-2-flash/issues/new?template=submit-video.yml)；通过后会先进入 Lab 合集，下一次每日同步时出现在本列表。

[lab]: https://www.sandbase.ai/lab/ai-videos/kimi-k3-2-flash?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[arena]: https://www.sandbase.ai/arena/text?models=moonshotai%2Fkimi-k3.2-flash&utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[keys]: https://www.sandbase.ai/console/keys?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[model]: https://www.sandbase.ai/model/moonshotai/kimi-k3.2-flash?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[sandbox]: https://www.sandbase.ai/landing/sandbox?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[vib3coded]: https://x.com/vib3coded/status/2135306925256622323
