# Say It Right

[![English](https://img.shields.io/badge/English-DCE1EA?style=for-the-badge)](README.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-18202C?style=for-the-badge)](README.zh-TW.md)

**你知道自己要什麼，只是不知道它叫什麼。**

![用白話描述，skill 說出專業名詞並在開工前確認](assets/demo-zh.gif)

靈感來自土豆姐 Lauren Tan（[@poteto](https://x.com/poteto)）說的：

> learn new words. you can only ask for what you can imagine
>
> 多學新詞，你只能要求你想像得到的東西。

這個 skill 會把你的白話換成專業名詞，並在 AI 動手**之前**先跟你確認。

## 有裝和沒裝的差別

你輸入：

> 幫我做一個網頁，往下滑東西會慢慢跑出來，照片可以左右換

**沒裝**：AI 用猜的，整頁做完，你才知道它有沒有聽懂。

**有裝**：它先問你：

> 開始前先確認，你要的是這樣嗎？
>
> 1. 「東西慢慢跑出來」：滑到哪一區，那一區才淡淡浮上來 → **Scroll reveal（捲動進場）**。可改：方向、快慢
> 2. 「照片可以左右換」：同一個位置，左右滑換下一張 → **Carousel（輪播）**。可改：要不要自動播
>
> 對的話回「對」，我就開始做。

你回「對」，或指出哪一項不對。下次直接說「scroll reveal」就行。

## 安裝

```bash
npx skills add mileshuang6666-del/pro-terms-coach
```

不會用終端機：下載 [SKILL.md](skills/say-it-right/SKILL.md)，在 Claude 裡上傳成 skill。

不用記指令，照平常的講法說就好。

**想讓它更穩定出現？** 要不要用 skill 是 AI 自己判斷的，偶爾會漏掉。把這句貼到 Claude 的個人指示，或 Claude Code 的 `CLAUDE.md`：

```text
當我用白話描述想做的效果、卻沒講出專業名詞時，先用 say-it-right 跟我確認再開始做。
```

## 對照範例

| 你說的 | 專業名詞 |
|---|---|
| 鏡頭往前靠近，旁邊的東西從兩側掠過 | Dolly in（推鏡） |
| 鏡頭不動，只有畫面變大 | Zoom in（變焦） |
| 滑到那裡東西才浮出來 | Scroll reveal（捲動進場） |
| 同一個位置左右滑換照片 | Carousel（輪播） |
| 送出按五次也只能算一筆訂單 | Idempotency（冪等性） |
| 錢流越多，線越粗的圖 | Sankey diagram（桑基圖） |

網頁、App、遊戲、影片、動畫、3D、圖片、簡報、程式、數據都能用。

## 有用嗎？

我們用 100 個虛構的需求做模擬測試，同一個 AI 有裝和沒裝的差別：

| | 有裝 | 沒裝 |
|---|---|---|
| 一句話有兩種意思時，猜對 | 86% | 60% |
| 完全理解錯 | 7% | 28% |

使用者和評審也都是 AI 扮的，比的是「準備怎麼做」，不是成品。網頁類看不出明顯差別。[測法、資料與限制](evals/README.md)

## 什麼時候不會出現

- 你已經用對專業名詞
- 小修改、修錯誤、翻譯、寫信這類日常工作
- 你說「直接做」

## 授權

[MIT](LICENSE)
