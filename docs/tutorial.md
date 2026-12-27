# Kimi K3.2 Flash tutorial: from prompt to video

English · [简体中文](zh-CN/tutorial.md) · [← Back to the collection](../README.md)

From a prompt to an MP4 in four steps. K3.2 Flash writes a web page; you play it and record it.

## 1. Start from a video you like

Open any title in the [collection](../README.md) to reach its page on [SandBase Lab][lab]: the video, the original post and, when the creator shared one, the prompt. Press **Recreate**. Lab opens the text arena with the post loaded and Kimi K3.2 Flash selected. Sign in, run it, and you get the HTML back, with a live preview.

No prompt shared? Write one with the [prompt guide](prompt-guide.md). It has a fill-in template.

## 2. Compare models on the same prompt

In the [text arena][arena], add one or two more models next to K3.2 Flash and run once. Every model gets the same words, and each result shows its cost and time. That is how the comparison posts in this collection were made: 8 of the 19 videos are in the Tests & comparisons category, and the one that shares its prompt ran K3.2 Flash against GPT-6.3 Astra — 27 minutes and $0.97 against 16 minutes and $4.32 ([@vib3coded][vib3coded]). It is also the quickest way to check a claim from the [comparison page](model-comparison.md) on your own task.

## 3. Or call the API

Kimi K3.2 Flash is `moonshotai/kimi-k3.2-flash` on SandBase, OpenAI-compatible. It was announced on December 22, 2026.

1. Create a key in the [console][keys] and export it: `export SANDBASE_API_KEY=<your key>`
2. Save your prompt as `prompt.txt`.
3. Run:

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

- `max_tokens: 128000`: the README example asks for 128,000 so a long single-file page is not cut off. The model data this list was built from reports no separate output cap.
- `--max-time 2700`: one creator's same-prompt run took 27 minutes ([@vib3coded][vib3coded]), so 45 minutes leaves room for a long page.
- `sed '/^```/d'` removes Markdown fences if the model added them.
- `usage` shows the tokens you were billed for. Input is billed at $0.30 per million tokens and output at $1.20 per million; cache reads bill at 0.02× the input rate. Prices are on the [model page][model].

Open `kimi.html` in a browser. If it is blank, open the developer console: the usual causes are a truncated file (raise `max_tokens`) or a CDN that did not load (ask for everything inline).

### With the SandBase CLI

The same call through the [SandBase CLI](https://www.npmjs.com/package/@sandbaseai/cli), which reads `SANDBASE_API_KEY` as well:

```bash
npx -y @sandbaseai/cli@latest inspect moonshotai/kimi-k3.2-flash   # input fields and price, free
jq -n --rawfile prompt prompt.txt '{max_tokens: 128000, messages: [{role: "user", content: $prompt}]}' > input.json
npx -y @sandbaseai/cli@latest run sandbase_moonshotai_kimi_k3_2_flash -f input.json --timeout 2700 -o result.json
```

`-o result.json` saves the response; the page is in the assistant message, as with the API.

## 4. Turn the page into a video

Most creators screen-record the page. To get the same clip every time, record it headlessly with [`scripts/record.mjs`](../scripts/record.mjs):

```bash
npm i -D playwright@1.56.1
npx playwright install chromium          # or use your installed Chrome: export RECORD_CHANNEL=chrome
node scripts/record.mjs kimi.html kimi.mp4 12 1920 1080   # 12 seconds at 1080p
```

It opens the page at the size you give, records for that many seconds, and converts to H.264 MP4 with ffmpeg. For a clean result, ask in the prompt for an autoplay camera move or a fixed-length loop (see the [prompt guide](prompt-guide.md)), so nothing depends on a mouse.

Want sound? The recording is picture only, so add audio in the edit; if you record the page yourself, capture the tab audio, not the microphone.

## Run generated code safely

The HTML is code you haven't read. Opening it from disk is usually fine for a single-file page, but it can still load scripts and make network requests. For anything you don't trust, or to run many pages automatically, use a [SandBase Sandbox][sandbox]: an isolated environment with a time limit and no access to your files or keys.

## Share it

Post your video on X with the prompt and mention Kimi K3.2 Flash. To have it added here, [submit it](https://github.com/sandbase-lab/awesome-kimi-k3-2-flash/issues/new?template=submit-video.yml); accepted posts go into the Lab collection and show up in this list on the next daily sync.

[lab]: https://www.sandbase.ai/lab/ai-videos/kimi-k3-2-flash?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[arena]: https://www.sandbase.ai/arena/text?models=moonshotai%2Fkimi-k3.2-flash&utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[keys]: https://www.sandbase.ai/console/keys?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[model]: https://www.sandbase.ai/model/moonshotai/kimi-k3.2-flash?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[sandbox]: https://www.sandbase.ai/landing/sandbox?utm_source=github&utm_medium=docs&utm_campaign=awesome-kimi-k3-2-flash
[vib3coded]: https://x.com/vib3coded/status/2135306925256622323
