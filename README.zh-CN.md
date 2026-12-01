# Five-S Story · 留人五步

[English](README.md) | **简体中文**

一个 Agent Skill，给 **X 短推、X 长文和短视频脚本**做写前策划和写后体检。它只盯一个问题：**读者在哪一步走掉了？**

![five-s-story 留人五步：停下、看下去、代入、看完、转发](assets/banner.png)

大部分内容没人看，不是因为做得不好看，而是没有把读者依次推过五件事：**停下、看下去、代入、看完、转发给朋友。** 哪一步断了，后面的步骤都白做。这个 skill 把这套思路做成了 Claude Code 里的两种用法；其他能读 `SKILL.md` 的 Agent 也能用。

> 思路来自 Tuan Le 的长文《A Masterclass On The Psychology Behind Addictive Storytelling》（[X，2026-11-30](https://x.com/tuanle/status/2127094045239566601)）。详见[来源与致谢](#来源与致谢)。

## 能做什么

| 用法 | 什么时候用 | 产出 |
|---|---|---|
| **写前策划** | 有选题或素材，还没写 | 一张策划卡：选一个已有格式、3 个以上开头候选、为什么链、只用"但是 / 所以"衔接的节拍表、一句话转述版 |
| **写后体检** | 已有稿子或脚本 | 五步各标**过 / 弱 / 断**，每个判断都指到原文哪句、视频哪个镜头；先找最早断掉的那一步，只给最小改法，不重写全文 |

支持三种形态：**X 短推、X 长文、短视频脚本**。同一步在不同形态里落点不同，比如 Stop：短推看首句，长文看封面加标题，短视频看首帧。

刻意**不做**的事：

- **不管文风。** 用词、语气、禁用句式听你自己的规则。
- **不编东西。** 凭据、数据、"大家都在用"这类社会证明，必须由你提供或者查得到出处，否则问你或者不用。
- **不把倾向说成定律。** 每条心理学依据在 [`principles.md`](skills/five-s-story/references/principles.md) 里都标了"较稳 / 倾向 / 经验"三档证据强度。

## 五步是什么

![留人五步总览](assets/overview.svg)

| 步骤 | 读者脑子里在发生什么 | 怎么做 |
|---|---|---|
| **1 Stop 停下** | 不到一秒决定划不划走。认得出的格式让人放心，猜不到的部分让人留意 | 套一个已经在爆的格式，再加一个读者猜不到的点 |
| **2 Stay 看下去** | 心里出现"想知道答案"的缺口；同时要快速搞清这是哪、谁在说、什么调性、该看什么 | 前 2 秒或第一句开一个问题，答案留后面，同时交代你凭什么讲 |
| **3 Feel 代入** | 进入故事后抵触变少；脑子"看得见"的内容才进得去 | 讲读者的生活，不讲产品功能；用能想象出画面的词 |
| **4 Finish 看完** | 默认出现过的东西都有用；没新信息就走神 | 每一拍带新信息，埋下的都回收，节拍之间用"但是 / 所以"接 |
| **5 Send 转发** | 人转发能让自己显得好的东西；高能量情绪更容易被转 | 一句话能转述；问自己"转发的人借这条能说自己什么" |

![格式 = 熟悉的壳 + 猜不到的点](assets/format.svg)

![为什么链](assets/why-ladder.svg)

![节拍之间用"但是 / 所以"](assets/but-therefore.svg)

## 安装

### 方式一：Claude Code 插件

```
/plugin marketplace add BAIKEMARK/five-s-story
/plugin install five-s-story@five-s-story
```

### 方式二：直接复制 skill 文件夹

```bash
git clone https://github.com/BAIKEMARK/five-s-story.git
# 所有项目都能用
cp -r five-s-story/skills/five-s-story ~/.claude/skills/
# 只在某个项目里用
cp -r five-s-story/skills/five-s-story <你的项目>/.claude/skills/
```

Windows PowerShell：

```powershell
git clone https://github.com/BAIKEMARK/five-s-story.git
Copy-Item -Recurse five-s-story\skills\five-s-story $HOME\.claude\skills\
```

其他支持 `SKILL.md` 格式的 Agent（比如读取 `.agents/skills/` 的）复制同一个文件夹即可。

## 怎么用

直接跟 Agent 说，下面这类说法都会触发：

- 「按五步帮我策划这条视频」「这条视频脚本怎么拍」
- 「按五步体检一下这篇，读者会在哪里流失？」
- 「这条为什么火？我能怎么套它的格式？」：贴原帖；视频的话贴字幕或口播转写，再加 3～6 张关键帧截图
- 英文同样可以："Audit this draft. Where will people drop off?"

输出语言跟着你走：用英文问，策划卡和体检报告就用英文写。

一份真实的体检报告和改稿前后对比：[`examples/audit-x-article.zh.md`](examples/audit-x-article.zh.md)。

## 仓库结构

```
skills/five-s-story/
├── SKILL.md                  # 流程、三种形态对照表、常见的坑、策划卡模板
└── references/
    ├── principles.md         # 每一步背后的心理学，附证据强度
    ├── formats.md            # 种子格式库 + 拆解爆款帖子 / 视频的流程
    └── checklist.md          # 体检表 + 报告模板
assets/                       # 示意图（原创，MIT）
examples/                     # 输出示例
.claude-plugin/               # Claude Code 插件与 marketplace 清单
```

格式库自带 13 个**未经验证的种子格式**。设计的用法是：把跑出来的爆款拆成格式卡，拿去用，记下结果；连续三次没起色的格式标为"存疑"。

## 来源与致谢

- **原始思路**：Tuan Le（[@tuanle](https://x.com/tuanle)），《A Masterclass On The Psychology Behind Addictive Storytelling》，X 长文，2026-11-30：<https://x.com/tuanle/status/2127094045239566601>。本仓库是对该文的中文重述和扩展，与原作者**无关联，也未经其背书**。文中引用的播放量是原作者自己报的数字。
- **图片**：仓库**不包含**原文配图。`assets/` 下的示意图都是为本仓库新画的；头图用 AI 生图工具生成。示意图里的字体是思源宋体和 Noto Sans SC 的子集（SIL 开源字体许可），嵌在图里，任何电脑上显示都一样。想看原作者的图，请读原文。
- **引用的研究**（在 `principles.md` 里有摘要）：Zajonc 1968（曝光效应）；Will Storr《故事的科学》里介绍的预测加工；Loewenstein 1994（好奇心的信息缺口理论）；Green & Brock 2000（叙事传输）；Stephens、Silbert & Hasson 2010（讲者与听者的神经耦合）；Gutman 1982（手段-目的链）；Reagan 等 2016（六种情感弧线）；Berger 2013《疯传》（社交货币）；Berger & Milkman 2012（什么让网络内容被疯传）。创作规则：契诃夫之枪；《南方公园》主创 Trey Parker 和 Matt Stone 的"但是 / 所以"。

## 许可

[MIT](LICENSE) © 2026 BAIKEMARK。许可只覆盖本仓库的文字和示意图，不覆盖原文。
