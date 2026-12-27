"""Every model-specific value for this list. The other scripts are generic and read from here."""
import os

ORIGIN = os.environ.get('LAB_ORIGIN', 'https://www.sandbase.ai').rstrip('/')
SITE = 'https://www.sandbase.ai'  # public links in READMEs and docs always use the canonical host

SLUG = 'kimi-k3-2-flash'
REPO = 'sandbase-lab/awesome-kimi-k3-2-flash'

CFG = dict(
    slug=SLUG,
    kind='code',
    name='Kimi K3.2 Flash',
    short='K3.2 Flash',  # how the prose refers to the model after the first mention
    vendor='Kimi (Moonshot)',
    model_id='moonshotai/kimi-k3.2-flash',
    repo=REPO,
    repo_url=f'https://github.com/{REPO}',
    campaign='awesome-kimi-k3-2-flash',
    lab_collection=f'{SITE}/lab/ai-videos/{SLUG}',
    lab_data=f'{ORIGIN}/lab/data/ai-videos/{SLUG}.json',
    media_prefix=f'{SITE}/lab/media/x/{SLUG}/',
    model_page=f'{SITE}/model/moonshotai/kimi-k3.2-flash',
    arena=f'{SITE}/arena/text?models=moonshotai%2Fkimi-k3.2-flash',
    evals=f'{SITE}/leaderboards',
    pelican=f'{SITE}/arena/pelican-test',
    keys=f'{SITE}/console/keys',
    sandbox=f'{SITE}/landing/sandbox',
    lab_home=f'{SITE}/lab/',
    all_collections=f'{SITE}/lab/ai-videos',
    user_agent=f'awesome-kimi-k3-2-flash-sync/1.0 (+https://github.com/{REPO})',
    html_out='kimi.html',
    # Output budget for the curl example. One creator's same-prompt run on this model took 27
    # minutes and billed $0.97 (@vib3coded), so a long page is possible; 128,000 leaves room for
    # one. The model data this list was built from reports no max_tokens cap.
    max_tokens=128000,
    max_tokens_limit=None,
    context_length=1048576,
    guide_patterns=2,  # numbered sections in docs/prompt-guide.md
    banner_title='Awesome Kimi K3.2 Flash',
    banner_sub='Videos · prompts · tutorial · model comparison',
    # Finished pieces only on the banner: no comparisons or other models' names.
    banner_skip=('vs', 'versus', 'comparison', 'compar', 'benchmark', 'test', 'opus', 'claude', 'sonnet',
                 'haiku', 'gpt', 'gemini', 'argon', 'deepseek', 'kimi', 'grok', 'qwen', 'glm', 'astra', 'muse'),
    not_affiliated={'en': 'Not affiliated with or endorsed by Kimi (Moonshot).',
                    'zh-CN': '与 Kimi（Moonshot）无隶属或背书关系。'},
    # No SandBase blog post on this model existed when the list shipped: reading=[] is supported by
    # build_readme.py (HAS_READING), which skips the reading section. Never invent links here.
    reading=[],
)

# README and prompt-index copy. Placeholders in {braces} are filled by build_readme.py
# ({name}, {short}, {model_id}, {html_out}, links such as {lab_stats} or {model_page}, counts {n}/{a}/{p}).
# Every fact here is sourced: `sandbase inspect moonshotai/kimi-k3.2-flash` (model id, context
# window, pricing), the model's announcement date (2026-12-22), the Lab collection's own posts
# (linked), the Lab Pelican Test leaderboard recorded on 2026-10-20 and the Lab Evals boards
# (Artificial Analysis snapshot 2026-10-19) recorded in the sibling lists, which have no row for
# this model yet.
COPY = {
    'en': {
        'switch': 'English · [简体中文](README.zh-CN.md)',
        'tagline': 'A curated list of **Kimi K3.2 Flash examples**: videos, prompts and demos made with Kimi K3.2 Flash, announced on December 22, 2026. Three.js 3D scenes, browser games, explainers and same-prompt comparisons, most of them written as one self-contained HTML page from a prompt, each one credited to its creator and linked to the original post.',
        'alt': 'Awesome Kimi K3.2 Flash: videos, prompts, tutorial and model comparison',
        'stats': '**{n} videos** from **{a} creators** · **{p}** with the creator\'s prompt · synced daily from [SandBase Lab]({lab_stats})',
        'start': 'Start here',
        'start_rows': [
            ('Watch the videos', '[Browse by category](#contents) below, or [play them full-size on SandBase Lab]({lab_quickstart})'),
            ('Copy a prompt', '[Prompt index](docs/prompts.md): every video that comes with its prompt'),
            ('Write your own prompt', '[Prompt guide](docs/prompt-guide.md): {guide_patterns} patterns and a fill-in template'),
            ('Make a video', '[Tutorial](docs/tutorial.md): prompt → HTML → MP4, with the API, the CLI and a recording script'),
            ('Pick a model', '[Kimi K3.2 Flash vs. GPT-6.3 Astra and Kimi K3](docs/model-comparison.md)'),
            ('Try it now', '[Run Kimi K3.2 Flash in the Lab arena]({arena_quickstart}), next to other models'),
        ],
        'goal': 'I want to…', 'where': 'Go to',
        'how': 'Click a preview to play the video. Click a title for the post, the prompt and **Recreate** on SandBase Lab. **@handle** links to the creator\'s post on X.',
        'contents': 'Contents',
        'featured': 'Featured',
        'show_all': 'Show all {n}',
        'recreate': 'Recreate a video with {name}',
        'recreate_body': [
            'Every video page on [SandBase Lab]({lab_recreate}) has a **Recreate** button: it sends the post to {short} in the Lab text arena and returns the code, ready to play in the browser.',
            '',
            'With the API, {name} is `{model_id}` on SandBase (OpenAI-compatible). Put a prompt in `prompt.txt`, create a key in the [console]({keys}), and run:',
        ],
        'recreate_after': 'Open `{html_out}` in a browser, or run it in a [SandBase Sandbox]({sandbox}) to keep generated code isolated. The call above asks for 128,000 tokens so a long single-file page is not cut off. Full walkthrough: [tutorial](docs/tutorial.md). Pricing: [model page]({model_page}).',
        'prompt_tag': 'prompt',
        'more': '**[See all {n} on SandBase Lab →]({lab_section})**',
        'faq': 'FAQ',
        'faq_items': [
            ('What is Kimi K3.2 Flash?', 'Kimi K3.2 Flash is a Kimi (Moonshot) model, announced on December 22, 2026. On SandBase it is `{model_id}`, with a 1,048,576-token context window; the model data this list was built from reports no separate output cap. It writes code — a self-contained HTML page — and the videos here are pages their creators recorded. Source: `sandbase inspect moonshotai/kimi-k3.2-flash`.'),
            ('How are these Kimi K3.2 Flash videos made?', 'The model doesn\'t render video. It writes a web page (HTML, in the examples here with Three.js), and the creator records the page playing. See the [tutorial](docs/tutorial.md).'),
            ('Where do I find the prompt for a video?', 'Videos tagged **prompt** come with the creator\'s prompt on their Lab page. The [prompt index](docs/prompts.md) lists all of them.'),
            ('How do I write a good Kimi K3.2 Flash prompt?', 'Name the renderer you want (the pelican here asks for Three.js), the look (a realistic style) and the deliverable (an edited video). To judge a prompt, run the same words on a second model in the arena and compare cost, time and result. Details and a template: [prompt guide](docs/prompt-guide.md).'),
            ('How do I use the Kimi K3.2 Flash API?', 'On SandBase the model id is `{model_id}` on the OpenAI-compatible `/v1/chat/completions` endpoint. One key works for every model. See [Recreate](#recreate) and the [model page]({model_page}).'),
            ('Is Kimi K3.2 Flash better than GPT-6.3 Astra?', 'One creator ran the same prompt on both — a voxel world inspired by Greek mythology inside a glass bottle: Kimi K3.2 Flash took 27 minutes and $0.97, GPT-6.3 Astra 16 minutes and $4.32 ([@vib3coded](https://x.com/vib3coded/status/2135306925256622323)), and asked viewers which did it better. There is no measured answer yet: the Lab [Evals boards]({evals}) have no Kimi K3.2 Flash row in the snapshot this list records (Artificial Analysis, 2026-10-19), and the [Pelican Test]({pelican}) has none either. Details: [model comparison](docs/model-comparison.md).'),
            ('How much does one video cost?', 'The one creator-reported cost in this collection is $0.97 for a 27-minute run on the voxel world in a glass bottle; the GPT-6.3 Astra run on the same prompt billed $4.32 ([@vib3coded](https://x.com/vib3coded/status/2135306925256622323)). The list price on SandBase is $0.30 per million input tokens and $1.20 per million output tokens, and cache reads bill at 0.02× the input rate. Pricing: [model page]({model_page}).'),
            ('Can I reuse these videos?', 'No, not by default. They belong to their creators. See [MEDIA-RIGHTS](MEDIA-RIGHTS.md).'),
        ],
        'contribute': 'Suggest a video',
        'contribute_body': 'Know a Kimi K3.2 Flash creation that should be here? [Open a submission]({repo_url}/issues/new?template=submit-video.yml) with the original X post. Accepted posts are added on SandBase Lab and show up here on the next daily sync. If this list helped you, a ⭐ helps others find it.',
        'credits': 'Credits & rights',
        'credits_body': [
            'Every video, prompt and post belongs to its creator. Cards credit the author and link to the original post. The MIT license covers this repository\'s scripts only. To correct a credit or remove a video, see [MEDIA-RIGHTS](MEDIA-RIGHTS.md).',
            '{not_affiliated}',
        ],
        'footer': 'Maintained by [SandBase Lab]({lab_home}) · [All AI video collections]({all_collections})',
        'p_title': 'Kimi K3.2 Flash prompts',
        'p_switch': 'English · [简体中文](zh-CN/prompts.md) · [← Back to the collection](../README.md)',
        'p_intro': '{n} Kimi K3.2 Flash videos whose creators shared the prompt. Open one to read the prompt, watch the video and **Recreate** it with {short} on SandBase Lab. New to prompting {short}? Start with the [prompt guide](prompt-guide.md).',
        'p_note': 'Each entry quotes the creator\'s post as published on X, where the prompt is shared. Some creators describe the brief rather than pasting the whole prompt — open the post on X to read the thread. Posts keep the creator\'s language.',
        'p_watch': 'Watch',
        'p_open': 'Recreate on SandBase Lab',
    },
    'zh-CN': {
        'switch': '[English](README.md) · 简体中文',
        'tagline': '精选 **Kimi K3.2 Flash 案例**合集：用 Kimi K3.2 Flash（2026 年 12 月 22 日发布）做出的视频、提示词和演示。包括 Three.js 3D 场景、浏览器游戏、讲解和同提示词对比，大多是模型根据提示词写成的单文件网页，均注明作者并链接原帖。',
        'alt': 'Awesome Kimi K3.2 Flash：视频、提示词、教程和模型对比',
        'stats': '共 **{n} 条视频**，来自 **{a} 位创作者** · **{p} 条**附作者提示词 · 每天从 [SandBase Lab]({lab_stats}) 同步',
        'start': '从这里开始',
        'start_rows': [
            ('看视频', '在下方 [按分类浏览](#contents)，或 [在 SandBase Lab 大屏播放]({lab_quickstart})'),
            ('复制提示词', '[提示词索引](docs/zh-CN/prompts.md)：所有附带提示词的视频'),
            ('自己写提示词', '[提示词写法](docs/zh-CN/prompt-guide.md)：{guide_patterns} 条写法和一个填空模板'),
            ('做一个视频', '[教程](docs/zh-CN/tutorial.md)：提示词 → HTML → MP4，含 API、CLI 调用和录屏脚本'),
            ('选模型', '[Kimi K3.2 Flash 对比 GPT-6.3 Astra 和 Kimi K3](docs/zh-CN/model-comparison.md)'),
            ('马上试试', '[在 Lab 竞技场运行 Kimi K3.2 Flash]({arena_quickstart})，和其他模型并排对比'),
        ],
        'goal': '我想…', 'where': '去这里',
        'how': '点击预览图播放视频；点击标题前往 SandBase Lab 查看原帖、提示词，并一键 **复刻**；**@作者** 链接到 X 原帖。',
        'contents': '目录',
        'featured': '精选',
        'show_all': '展开全部 {n} 条',
        'recreate': '用 {name} 复刻视频',
        'recreate_body': [
            '[SandBase Lab]({lab_recreate}) 的每个视频页都有 **复刻** 按钮：在 Lab 文本竞技场把帖子内容发给 {short}，返回可在浏览器直接播放的代码。',
            '',
            '用 API 的话，{name} 在 SandBase 上的模型 ID 是 `{model_id}`（兼容 OpenAI）。把提示词写进 `prompt.txt`，在 [控制台]({keys}) 创建 Key，然后运行：',
        ],
        'recreate_after': '用浏览器打开 `{html_out}`，或在 [SandBase Sandbox]({sandbox}) 中运行，让生成的代码保持隔离。上面的示例给到 128000 token，避免较长的单文件页面被截断。完整步骤见 [教程](docs/zh-CN/tutorial.md)，价格见 [模型页]({model_page})。',
        'prompt_tag': '提示词',
        'more': '**[在 SandBase Lab 查看全部 {n} 条 →]({lab_section})**',
        'faq': '常见问题',
        'faq_items': [
            ('Kimi K3.2 Flash 是什么？', 'Kimi K3.2 Flash 是 Kimi（Moonshot）的模型，2026 年 12 月 22 日发布。在 SandBase 上它的模型 ID 是 `{model_id}`，上下文窗口 1,048,576 token；本列表所依据的模型数据没有报告单独的输出上限。它写代码——一个独立的 HTML 页面——这里的视频都是作者把页面录制下来的结果。来源：`sandbase inspect moonshotai/kimi-k3.2-flash`。'),
            ('这些 Kimi K3.2 Flash 视频是怎么做出来的？', '模型并不直接渲染视频。它写出一个网页（HTML，这里的例子用的是 Three.js），作者再把页面播放过程录下来。见 [教程](docs/zh-CN/tutorial.md)。'),
            ('在哪里找到视频的提示词？', '标有 **提示词** 的视频，其 Lab 页面上有作者的提示词。[提示词索引](docs/zh-CN/prompts.md) 列出了全部。'),
            ('怎么写好 Kimi K3.2 Flash 提示词？', '指明渲染方式（这里的鹈鹕要求用 Three.js）、画面风格（写实风格）和交付物（剪辑好的视频）。想判断一条提示词，就把它原样同时跑在竞技场里的另一个模型上，比较花费、耗时和结果。详细写法和模板见 [提示词写法](docs/zh-CN/prompt-guide.md)。'),
            ('怎么调用 Kimi K3.2 Flash API？', '在 SandBase 上模型 ID 是 `{model_id}`，使用兼容 OpenAI 的 `/v1/chat/completions` 接口，一个 Key 调用所有模型。见 [复刻](#recreate) 和 [模型页]({model_page})。'),
            ('Kimi K3.2 Flash 比 GPT-6.3 Astra 更强吗？', '一位创作者把同一提示词同时跑在两个模型上——一只装在玻璃瓶里的、取材希腊神话的体素世界：Kimi K3.2 Flash 用了 27 分钟、$0.97，GPT-6.3 Astra 用了 16 分钟、$4.32（[@vib3coded](https://x.com/vib3coded/status/2135306925256622323)），并问观众哪一个做得更好。目前没有实测结论：本列表记录的 Lab [Evals 榜单]({evals}) 快照（Artificial Analysis，2026-10-19）里没有 Kimi K3.2 Flash 这一行，[Pelican Test]({pelican}) 里也没有。详见 [模型对比](docs/zh-CN/model-comparison.md)。'),
            ('做一个视频要花多少钱？', '本合集里唯一由创作者报告的花费，是玻璃瓶体素世界那次 27 分钟运行 $0.97；同一提示词下 GPT-6.3 Astra 计费 $4.32（[@vib3coded](https://x.com/vib3coded/status/2135306925256622323)）。SandBase 标价为每百万输入 token $0.30、每百万输出 token $1.20，缓存读取按输入价的 0.02 倍计费。价格见 [模型页]({model_page})。'),
            ('可以转用这些视频吗？', '默认不可以，视频归作者所有。见 [MEDIA-RIGHTS](MEDIA-RIGHTS.md)。'),
        ],
        'contribute': '推荐作品',
        'contribute_body': '发现了应该收录的 Kimi K3.2 Flash 作品？附上 X 原帖 [提交给我们]({repo_url}/issues/new?template=submit-video.yml)。通过后会先加入 SandBase Lab，下一次每日同步时出现在这里。觉得有用的话，点个 ⭐ 能让更多人看到。',
        'credits': '致谢与权利',
        'credits_body': [
            '所有视频、提示词和帖子归作者所有。每张卡片都注明作者并链接原帖。MIT 许可证只覆盖本仓库的脚本。更正署名或下架视频请见 [MEDIA-RIGHTS](MEDIA-RIGHTS.md)。',
            '{not_affiliated}',
        ],
        'footer': '由 [SandBase Lab]({lab_home}) 维护 · [全部 AI 视频合集]({all_collections})',
        'p_title': 'Kimi K3.2 Flash 提示词',
        'p_switch': '[English](../prompts.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)',
        'p_intro': '共 {n} 条 Kimi K3.2 Flash 视频，作者公开了提示词。打开即可查看提示词、观看视频，并在 SandBase Lab 上用 {short} 一键 **复刻**。第一次写 {short} 提示词？先看 [提示词写法](prompt-guide.md)。',
        'p_note': '每条都按 X 上发布的原文引用作者帖子。有的作者描述的是需求而不是完整提示词，请打开 X 原帖查看讨论串。帖子原文保留作者语言。',
        'p_watch': '观看',
        'p_open': '在 SandBase Lab 复刻',
    },
}

# Labels mirror shared/ai-videos.ts VIDEO_CATEGORIES in the Lab repo.
CATEGORIES = {
    '3d-scene': ('3D scenes', '3D 场景'),
    'motion-graphics': ('Motion graphics', '动效'),
    'game': ('Games', '游戏'),
    'ui-demo': ('Product UI', '产品界面'),
    'particles': ('Particles & shapes', '粒子与形状'),
    'data-viz': ('Charts & diagrams', '图表图解'),
    'kinetic-type': ('Kinetic type', '文字动效'),
    'explainer': ('Explainers', '讲解'),
    'launch-film': ('Launch films', '发布片'),
    'short-film': ('Short films', '短片'),
    'music-video': ('Music videos', '音乐视频'),
    'anime': ('Anime', '动画'),
    'action': ('Action', '动作'),
    'ad': ('Ads', '广告'),
    'comparison': ('Tests & comparisons', '测试对比'),
    'showcase': ('Model showcases', '模型展示'),
}


def utm(medium, content=None):
    q = f'utm_source=github&utm_medium={medium}&utm_campaign={CFG["campaign"]}'
    return q + (f'&utm_content={content}' if content else '')
