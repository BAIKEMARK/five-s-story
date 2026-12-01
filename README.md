# Five-S Story · Stop → Stay → Feel → Finish → Send

**English** | [简体中文](README.zh-CN.md)

An agent skill that plans and audits **X posts, X long-form articles and short-video scripts** around one question: *at which step does the audience leave?*

![five-s-story: Stop, Stay, Feel, Finish, Send](assets/banner.png)

Most content doesn't fail because it looks bad. It fails because the audience isn't carried through five things in order: **stop scrolling, keep watching, care, finish, and send it to a friend.** Break one step and everything after it is wasted. This skill turns that idea into two working modes for Claude Code (and any agent that reads `SKILL.md` skills).

> Based on Tuan Le's article *A Masterclass On The Psychology Behind Addictive Storytelling* ([X, 2026-11-30](https://x.com/tuanle/status/2127094045239566601)). See [Source & credits](#source--credits).

## What it does

| Mode | When | What you get |
|---|---|---|
| **Plan** (before writing) | You have a topic or raw material | A *planning card*: a borrowed format, 3+ opening lines, the "why-ladder", a beat sheet linked only by *but / therefore*, and the one-sentence retell |
| **Audit** (after writing) | You have a draft or a script | Each step marked **pass / weak / broken** with the exact line or shot as evidence, the earliest leak identified first, and minimal fixes, not a rewrite |

It covers three forms: **X short posts, X long-form articles, and short-video scripts.** Each of the five steps lands in a different place for each form (first line vs. cover + title vs. first frame).

What it deliberately does **not** do:

- **Style.** Wording, tone and banned phrases stay with your own style rules.
- **Invent things.** Credentials, data and social proof ("everyone's using it") must come from you or a citable source. Otherwise the skill asks you or leaves them out.
- **Treat tendencies as laws.** Every psychological claim is tagged *solid / tendency / practitioner rule* in [`principles.md`](skills/five-s-story/references/principles.md).

## The five steps

![The five-step flow](assets/overview.svg)

| Step | What happens in the reader's head | The move |
|---|---|---|
| **1 Stop** | Decides in under a second. A familiar format feels safe; something unpredictable grabs attention. | Borrow a format that's already working, plus one thing they can't predict. |
| **2 Stay** | Notices a gap between what they know and want to know; needs to orient fast (where, who, what vibe, what to watch). | Open a question in the first 2 seconds or first line, hold the answer, and show why you're credible. |
| **3 Feel** | Inside a story, people push back less. They only get pulled in by what they can picture. | Talk about their life, not your features. Use words people can picture. |
| **4 Finish** | Assumes everything shown will matter; zones out when nothing new arrives. | Every beat brings new info; every setup pays off; beats link by *but / therefore*. |
| **5 Send** | Shares what makes *them* look good; high-arousal emotions spread. | Make it retellable in one sentence; ask "what does sharing this say about the sharer?" |

![Format = familiar shell + twist](assets/format.svg)

![The why-ladder](assets/why-ladder.svg)

![But / therefore, never "and then"](assets/but-therefore.svg)

## Install

### Option A: Claude Code plugin

```
/plugin marketplace add BAIKEMARK/five-s-story
/plugin install five-s-story@five-s-story
```

### Option B: copy the skill folder

```bash
git clone https://github.com/BAIKEMARK/five-s-story.git
# all projects
cp -r five-s-story/skills/five-s-story ~/.claude/skills/
# or just one project
cp -r five-s-story/skills/five-s-story <your-project>/.claude/skills/
```

On Windows PowerShell:

```powershell
git clone https://github.com/BAIKEMARK/five-s-story.git
Copy-Item -Recurse five-s-story\skills\five-s-story $HOME\.claude\skills\
```

Other agents that support the `SKILL.md` format (for example ones that read `.agents/skills/`) can use the same folder.

## Usage

Just talk to your agent. The skill triggers on requests like:

- "Plan this short video about X with the five steps."
- "Audit this draft. Where will people drop off?"
- "Why did this post go viral, and how can I reuse its format?" (paste the post, or a video's transcript + 3–6 keyframe screenshots)
- 「按五步体检一下这篇」「这条视频脚本怎么拍」「拆一下这条爆款的格式」

The skill files are written in Chinese, but output follows your language: ask in English and you get an English planning card or audit.

A real audit (Chinese) with before/after: [`examples/audit-x-article.zh.md`](examples/audit-x-article.zh.md).

## Repository layout

```
skills/five-s-story/
├── SKILL.md                  # workflow, per-form table, common pitfalls, planning-card template
└── references/
    ├── principles.md         # the psychology behind each step, with evidence strength
    ├── formats.md            # seed format library + how to dissect a viral post or video
    └── checklist.md          # audit checklist + report template
assets/                       # diagrams (original, MIT)
examples/                     # sample output
.claude-plugin/               # Claude Code plugin + marketplace manifests
```

The format library starts with 13 **unverified seed formats**. The intended loop: dissect posts that worked into format cards, use them, record results, and mark formats that fail three times as doubtful.

## Source & credits

- **Original idea:** Tuan Le ([@tuanle](https://x.com/tuanle)), *A Masterclass On The Psychology Behind Addictive Storytelling*, X article, 2026-11-30: <https://x.com/tuanle/status/2127094045239566601>. This repo is an independent restatement and extension in Chinese. It is **not affiliated with or endorsed by** the author. View counts quoted from the article are the author's own figures.
- **Images:** the article's original images are **not** included. All diagrams in `assets/` were drawn for this repo; the banner was generated with an AI image tool. Diagram fonts are subsets of Source Han Serif SC and Noto Sans SC (SIL Open Font License), embedded so they render the same everywhere. Read the original for the author's visuals.
- **Research referenced** (summarised in `principles.md`): Zajonc 1968 (mere exposure); predictive processing as popularised in Will Storr's *The Science of Storytelling*; Loewenstein 1994 (information-gap theory of curiosity); Green & Brock 2000 (narrative transportation); Stephens, Silbert & Hasson 2010 (speaker–listener neural coupling); Gutman 1982 (means-end chain); Reagan et al. 2016 (six emotional arcs); Berger 2013 *Contagious* (social currency); Berger & Milkman 2012 (what makes online content viral). Craft rules: Chekhov's gun; Trey Parker & Matt Stone's "but / therefore".

## License

[MIT](LICENSE) © 2026 BAIKEMARK. The license covers this repo's text and diagrams, not the original article.
