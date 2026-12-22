# Say It Right

[![English](https://img.shields.io/badge/English-18202C?style=for-the-badge)](README.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-DCE1EA?style=for-the-badge)](README.zh-TW.md)

**You know what you want. You just don't know what it's called.**

![You describe it in everyday words; the skill names the technique and confirms before building](assets/demo.gif)

Inspired by Lauren Tan ([@poteto](https://x.com/poteto)):

> learn new words. you can only ask for what you can imagine

An agent skill that turns your everyday description into the expert term, and checks it with you *before* the AI starts building.

## Before and after

You type:

> Make me a web page. Things slowly show up as you scroll, and you can swipe the photos left and right.

**Without the skill**, the AI guesses, builds the whole page, and you find out at the end whether it understood.

**With the skill**, it asks first:

> Before I start, is this what you want?
>
> 1. "Things slowly show up": each section fades in when you scroll to it → **Scroll reveal**. You can change: direction, speed
> 2. "Swipe the photos": one spot, swipe to see the next photo → **Carousel**. You can change: autoplay or not
>
> If that's right, say "yes" and I'll start.

You say "yes", or point at the line that's wrong. Next time, you can just ask for a scroll reveal.

## Install

```bash
npx skills add mileshuang6666-del/pro-terms-coach
```

No terminal? Download [SKILL.md](skills/say-it-right/SKILL.md) and upload it as a skill in the Claude app.

There is no command to remember. Describe what you want in your own words.

**Want it to kick in more reliably?** The AI decides when to use a skill, so it can occasionally miss one. Paste this into your personal instructions in Claude, or into `CLAUDE.md` for Claude Code:

```text
When I describe an effect in everyday words without naming the technique, use say-it-right to confirm it with me before you start.
```

## What it sounds like

| You say | It's called |
|---|---|
| The camera moves closer and things pass by on both sides | Dolly in |
| The camera stays put, the picture just gets bigger | Zoom in |
| Things fade in when I scroll to them | Scroll reveal |
| Swipe to see the next photo in the same spot | Carousel |
| Pressing the order button five times should still make one order | Idempotency |
| Lines that get thicker where more money flows | Sankey diagram |

It works for web, apps, games, video, animation, 3D, images, slides, code and data.

## Does it help?

In a simulated test of 100 made-up requests, an AI with this skill matched what the person had in mind better than the same AI without it:

| | With | Without |
|---|---|---|
| Read an ambiguous phrase the right way | 86% | 60% |
| Read it the wrong way | 7% | 28% |

The users and the judges were AI too, and plans were compared, not finished work. Web pages showed no clear gain. [Method, data and limits](evals/README.md)

## When it stays quiet

- You already used the right term
- Small changes, bug fixes, translation, email and other everyday tasks
- You said "just do it"

## License

[MIT](LICENSE)
