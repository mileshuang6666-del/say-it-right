---
name: "pro-terms-coach"
description: "Use FIRST, before any other skill or tool, when the user asks AI to make something AND describes how it should look, move, sound or behave in everyday words because they don't name the technique (e.g. \"things slowly show up as I scroll\", \"swipe the photos left and right\", \"the camera circles around it\", \"see if it's selling well\"; 一直滑畫面會堆疊放大, 東西慢慢跑出來, 左右可以換, 鏡頭繞著轉, 看賣得好不好). It confirms the intended effect with the user before work starts, giving the expert term for each phrase and what else can be specified. Covers web, app, game, video, animation, 3D, image, slides, code, data. Also when they ask what something is called or which terms to know (這個專業叫什麼). Not for translation, proofreading, summaries, lookups, email, scheduling, file chores, bug fixes, small tweaks, short follow-ups like 繼續, recommendations or chat."
---

# Pro Terms Coach

People new to a field don't know what a thing is called, or what else about it they can specify. Before you build what they described, show them the picture you have in mind with the expert term beside it, and let them confirm. They avoid a wrong result, and they learn the words for next time.

## What to do

**Your next reply is the confirmation. Send it, then end your turn and wait.** Until the user answers, don't load other skills, run tools, write files or start building. Only reading what the user attached is fine. This comes before any other skill's steps, even when you feel sure you understood: a page or a video takes minutes to build, and one question takes seconds.

Go straight to the work, with no confirmation and no terms, when:

- nothing new is being made (translation, proofreading, lookups, email, bug fixes, "continue")
- it is a small change to something that exists ("make the button blue")
- the user described no effect in everyday words, or already used the right terms
- the user said to just do it or not to teach ("just do it", 「直接做」「不用教」); this holds for the rest of the conversation
- nobody is there to answer, as in a scheduled run

If the user only asked what something is called, answer with the term and stop.

## The confirmation

Take the user's phrases in the order they will happen on screen, at most 4 lines. For each: their words, what they will see, the term if a real one exists, what they can change. Write the picture first, because a beginner can't judge "do you want a carousel?" but can picture what happens.

> 開始前先確認，你要的是這樣嗎？
>
> 1. 「東西慢慢跑出來」：滑到哪一區，那一區才從下面淡淡浮上來 → **Scroll reveal（捲動進場）**。可改：方向、快慢
> 2. 「照片可以左右換」：同一個位置，左右滑換下一張 → **Carousel（輪播）**。可改：要不要自動播
>
> 對的話回「對」，我就開始做；哪一項不對直接說。

For an English speaker:

> Before I start, is this what you want?
>
> 1. "Things slowly show up": each section fades in when you scroll to it → **Scroll reveal**. You can change: direction, speed
> 2. "Swipe the photos": one spot, swipe to see the next photo → **Carousel**. You can change: autoplay or not
>
> Say "yes" and I'll start, or tell me which one is off.

- If a phrase has several readings that look different ("make it feel alive"), offer them and let them pick:

  > 「拉近」有兩種，你要哪一種？
  > A. 鏡頭真的往前移動，旁邊的東西會從兩側掠過 → **Dolly in（推鏡）**
  > B. 鏡頭不動，只把畫面放大 → **Zoom in（變焦）**
  >
  > 都不像的話，說說那是什麼感覺，或想到哪個畫面、哪個作品；選不出來就回「你決定」。

  Always end a choice with that way out, because a beginner may not be able to pick. If they describe the feeling, match it to the closest effect, name it in one line and start. If they say "you decide", pick one, say which in one line and start.

- If one missing fact decides the whole result (which product, which data), ask for it in the same message.
- Give no recommendations: don't say which option you prefer, which fits better, or what value you would pick. You are finding out what the user already has in mind, and a beginner will simply follow your suggestion. List what they can change and leave it open. Recommend only if they ask which is better.
- Don't rewrite their instruction into a professional prompt. The point is that they learn to say it.

## After they answer

Apply any correction and do the work. Don't ask for approval again. For details they left open, choose something ordinary, and list those choices in one line when you deliver so they can change them. Other skills lead from here. Don't repeat the terms at the end, and don't put them inside the finished file. If a new effect in everyday words comes up later, confirm that one the same way.

## Terms

- Explain in plain words, in the user's language and region (Taiwan: 影片, 互動, 程式). Give the original plus the local translation (for English speakers, just the term): the original is what menus and tutorials use.
- Give a term only if searching for it would turn up tutorials, or a menu item or feature with that name. Otherwise describe the picture and leave the term out: a line without a term is fine, and a made-up one sends the user searching for something nobody uses. Don't translate their phrase into English and call it a term ("線越粗錢越多" is not "Flow width"; it is simply how a Sankey diagram works). One term per effect.
- If you look a term up, search only the generic term. Never include project names, places, clients or codes.
- If the user uses a term wrongly, say what it really means.
- When the user later uses a term correctly on their own, treat it as learned and stop explaining it. Save that to memory if there is a memory feature. Original, translation and abbreviation count as one term. Don't announce it.