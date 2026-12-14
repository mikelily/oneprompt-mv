# OnePrompt MV

Music Video · Podcast Highlights · Creative Coding ｜ 蒼月喵的 AI 影音製作實驗室

**從一個題目，到一支有字幕的 MV。** 把這份製作筆記交給你的 AI，讓它照你的選曲習慣、畫風和預算，寫出一套你自己的 Skill。

## 快速開始實測｜今年怎麼又過完了？

[![點圖看完整 MV。台北的跨年煙火下，女兒和媽媽靠在一起笑。](media/year-end.jpg)](https://youtu.be/drVlO2U15pE)

**[▶ 看完整 MV](https://youtu.be/drVlO2U15pE)**　·　[看原始題目與製作紀錄](YEAR-END.md)　·　[跳到十秒自拍](https://youtu.be/drVlO2U15pE?t=177)

平常 Suno 生完歌，我一定要自己挑。這次我在新的工作區裝好 Skill，選「快速開始」，只給一個題目和一段描述。六首歌裡要用哪一首，連這件事我都交給 AI 了。

| 從題目到選曲 | 剪成一支 MV | 這次我回覆了幾次？ |
| --- | --- | --- |
| 3 款編曲、6 首候選，6 分 39 秒選定 | 47 幅畫面、64 鏡<br>全程約 52 分 06 秒<br>（**實際製作約 27 分 30 秒**） | 1 次，確認 Suno 的 WAV 下載額度 |

畫面都做好了，換 AI 等我確認下載 WAV。這次等了約 24 分 36 秒，這段時間只算在全程裡。

想看 AI 怎麼處理「改天，改天」，可以從 [第二次副歌](https://youtu.be/drVlO2U15pE?t=116) 開始。想自己試一次，複製下面這段就好。

## 複製這段給 Codex

```text
請讀取 https://github.com/mikelily/oneprompt-mv 的 README.md 和 BUILD.md，取得完整專案。
先問我開始模式與選配功能，再依 SETUP.md 在我的工作區建立個人 MV Skill。
沿用已有工具，列出缺項及可能費用。先做計畫測試，等我給題目才生成。
```

如果 AI 無法直接讀網址，下載 ZIP、解壓縮，在 Codex 開啟資料夾，請它讀取這三份文件。私人預覽期間需要專案存取權。

### 先選兩件事

**怎麼開始？** [快速開始](QUICKSTART.md)自動完成導演版，想聊聊自己的偏好就選 [AI 訪談或進階自訂](SETUP.md)。

**需要哪些擴充？** [Podcast](extensions/PODCAST.md) · [直式短片](extensions/SHORTS.md) · [多語字幕](extensions/SUBTITLES.md) · [品牌](extensions/BRANDING.md) · [上架套件](extensions/YOUTUBE.md) · [趨勢研究](extensions/RESEARCH.md)。可全選、略過或日後追加。

快速模式裝好後，試著說「$my-mv 一個人搭末班車回海邊老家，車票背面還有小時候畫的地圖。」

AI 會寫詞和三款獨立編曲，試聽選歌、對時、建立角色板、分鏡、驗圖、製作動畫和字幕，最後交付橫式影片。需有對應的工具、授權與額度。沒有 Suno 連線會先交付三款可貼稿，不能試聽時由你挑歌。預算不明或額度用完會存進度，恢復後說「繼續製作」即可。

**定稿 WAV 怎麼拿？**　快速開始會在選完擴充後問一次是否自動下載。AI 訪談在聊選歌時問，進階自訂在設定額度時問。偏好保存在本機。AI 只下載最後選定的那一首，每件作品最多使用 1 次下載額度，不加購。

> **一鍵製作中可能需要你回覆一次。** 實測時，開啟自動下載後，Suno 仍要求確認這次使用的額度。遇到這種情況，AI 會先告訴你選了哪一首、要用多少額度。回覆同意，或提供同一版本的 WAV，就能接著剪片，不用重新生歌。

[查看下載設定與製作時間統計](guides/SESSION.md)

## Penny 的月台旅行

同一個回頭，換八種畫法。選一個代號交給 AI，或混搭兩種 [畫風描述](guides/LOOKS.md)。

| S01　溫暖手繪故事插畫 · 預設 | S02　日系青春動畫 |
| --- | --- |
| ![手繪](gallery/S01.jpg) | ![青春](gallery/S02.jpg) |
| **S03　電影感動畫** | **S04　水彩旅行繪本** |
| ![動畫](gallery/S03.jpg) | ![水彩](gallery/S04.jpg) |
| **S05　寫實電影攝影** | **S06　復古油畫** |
| ![攝影](gallery/S05.jpg) | ![油畫](gallery/S06.jpg) |
| **S07　奇幻塔羅** | **S08　都市 Lo-Fi** |
| ![塔羅](gallery/S07.jpg) | ![都市](gallery/S08.jpg) |

### 畫風選好了，換誰上車？

Penny 僅供比較畫風，請用自己的角色製作 MV。你可以提供有權使用的正面、斜側面、全身與服裝參考照，或讓 AI 依故事設計新角色。

主角和出現兩鏡以上的配角，都先做一份 [角色 IP 設計圖](guides/CHARACTER.md)。畫出正面、側面、背面，標出頭身比例，再補上幾種表情、常用動作和服裝配色。每次生圖都附上同一份設計圖，換鏡頭時也能核對髮型、身形和配件。

[編曲與選歌](guides/MUSIC.md) · [字音校正](guides/PRONUNCIATION.md) · [連戲](guides/SCENE.md) · [檢查手指與左右手](guides/IMAGE-QC.md) · [動畫選單](guides/ANIMATION.md) · [跨對話續作](guides/RECOVERY.md)

## 你想在哪一步加入？

| 手邊有什麼 | 可以直接這樣說 |
| --- | --- |
| 一個念頭 | 「寫一首關於沒跑出好成績的歌。安慰我的人只問蛋餅要不要加起司。暖色手繪，預算內直接做完。」 |
| 想自己當製作人 | 「先談歌詞，給我兩種編曲。我挑完歌，再給我看角色和第一鏡。」 |
| 已經有歌 | 「用這份 MP3 和 SRT，保留時間碼。做成雨夜插畫 MV，副歌才開始下雨。」 |
| 只想改一鏡 | 「第 33 鏡的煙火少一半，留住水面的光，先讓我看四秒。」 |

[建立個人 Skill](BUILD.md)　·　[分鏡與程式特效](DIRECTOR.md)　·　[用 FFmpeg 試剪](PREVIEW.md)

## 導演筆記｜一抬頭，剛好是你

[![兩人抬頭看台北 101 煙火，切到眼中倒影，再拉開河岸全景](media/cuts.jpg)](https://youtu.be/ht2QLVwhj78?t=125)

**[▶ 看完整 MV](https://youtu.be/ht2QLVwhj78)**　·　[從煙火段落開始](https://youtu.be/ht2QLVwhj78?t=125)　·　[拆解這三個鏡頭](DIRECTOR.md)

### 為什麼要切到眼睛？

「滿天煙火，映在眼睛裡」只有幾秒。如果一直拍天空，觀眾只記得煙火。我把中間兩秒留給一雙眼睛，等歌詞唱到「這一年」，才讓整座城市回來。

下面是第 33 鏡的成片節錄。展開原圖，可以找找看哪些光是後來用程式加上的。

![台北夜空煙火與河面，四秒無聲循環](media/taipei.gif)

<details>
<summary>對照原始插畫</summary>

![同一段河岸與台北 101 的原始分鏡](media/still.jpg)

</details>

## 愚者出發，你先看見帽子還是懸崖？

**《塔羅練習中》EP01 · 35 秒同步對照**　左邊是原版運鏡，右邊加了程式動畫。按下播放，跟著阿喵的目光從帽子移到腳下。你在哪一秒開始替她緊張？

https://github.com/user-attachments/assets/c5d1da3d-c7c0-4c1a-a047-2977b1a2245d

播放器沒載入時，可到 [MP4 檔案頁](media/fool.mp4) 下載完整對照影片（35 秒，7.55 MB）。

**再看一次，試著只看右邊。** 第 7 秒，黃靴踩上岩台時，留意靴子旁飄過的花瓣。兩邊共用同一段對話、字幕和剪點。從 EP00 到 EP01，我開始用程式讓插畫裡的局部動起來。這次把 EP01 同一段剪了兩遍，看看這些小動作會怎麼影響你讀牌。

### 從 EP00 到 EP01，看看插畫怎麼動起來

兩集完整版都在 YouTube。挑一段主持人解牌的畫面，看看是什麼把你的目光帶到下一個細節。

| 完整節目 | 可以留意的地方 |
| --- | --- |
| [EP00｜節目序章：一起翻開第一張牌](https://youtu.be/QAXvpxK97ng) | 先看插畫停留多久，鏡頭又在哪一句話切換。 |
| [EP01｜零號愚者：想出發，又怕太衝動？](https://youtu.be/19gtkUHv2Gs) | 再看加入程式動畫後，光影和花瓣怎麼引導視線。 |

[到 Apple Podcasts 聽《塔羅練習中》](https://podcasts.apple.com/tw/podcast/id6846467031)　·　[自己試做微光動畫](DIRECTOR.md#微光練習)

## 我最近還在試什麼？

最近在玩 Suno Style Lab，想看看鎖住幾個喜歡的聲音，再隨機換配器會怎麼樣。等我多試幾首，有心得再來改版分享。這一版還沒加入。

## 使用範圍

程式、特效程式範例、文件與範本採 [MIT 授權](LICENSE)，可學習、修改及建立個人技能，散布時請保留授權聲明。Penny 角色、gallery 與 media 素材、歌曲、MV、Podcast 及外部示範作品不在上述授權內，僅供觀摩，權利由各權利人保留。可按本專案指引在本機試剪示例，請勿將展示角色或素材用於自己的成品。自己的作品無須向我分潤或冠名，仍須遵守所用服務及素材條款。支持創作完全自願。

## 剪片的時候，來聽我們聊天

| Apple Podcasts | 從哪裡開始聽 |
| --- | --- |
| [**Penny喵喵Talk** ↗](https://podcasts.apple.com/tw/podcast/id1806911194) | 我和 Penny 聊旅行和生活裡的意外。想聽一趟家族旅行怎麼變成求生記，可以從 EP38 富國島那集開始。 |
| [**塔羅練習中** ↗](https://podcasts.apple.com/tw/podcast/id6846467031) | 跟著我們從生活裡練習讀牌。從 EP00 的節目序章出發，再跟 EP01 的零號愚者一起踏出第一步。 |

## 支持蒼月喵

如果這份筆記幫你剪出了第一支 MV，歡迎到 [Threads](https://www.threads.com/@ncueaul.ai.artist) 分享給我看。想請我喝杯咖啡，也可以選一個常用的 App 掃碼支持。

<details>
<summary><strong>打開收款碼　·　OKX Pay ／ Binance Pay</strong></summary>

| OKX Pay · 蒼月喵 | Binance Pay · MoonCat0508 |
| :---: | :---: |
| [<img src="media/okx-pay.jpg" width="280" alt="OKX Pay 蒼月喵收款碼">](media/okx-pay.jpg) | [<img src="media/binance-pay.jpg" width="280" alt="Binance Pay MoonCat0508 收款碼">](media/binance-pay.jpg) |

點圖可看原尺寸。請用對應 App 掃碼，核對收款人、幣別和金額。幣安請掃中間的大碼，左下角的小碼是下載 App 用的。

</details>

<details>
<summary><strong>我的日常消費方式　·　OKX 支付卡邀請</strong></summary>

把賺到的 U 換回台幣再提領，對我來說有點麻煩。我現在常用 OKX 支付卡，把穩定幣餘額直接拿來付日常開銷。如果你也有類似需求，這是我自己用得順手、想推薦給你的方式。

[<img src="media/okx-card.jpg" width="320" alt="蒼月喵的 OKX 支付卡邀請圖，點開看原尺寸">](media/okx-card.jpg)

我的邀請碼是 **20026284**。這張圖用於申辦邀請，掃碼不會轉帳給我。使用邀請碼時，我可能獲得推薦獎勵。適用地區、支援幣別和費用請查看 [OKX 支付卡說明](https://www.okx.com/zh-hant/pay) 與[費用表](https://www.okx.com/zh-hant/help/what-fees-apply-when-im-using-my-okx-card)。

</details>

---

**蒼月喵**　[Instagram](https://www.instagram.com/ncueaul.ai.artist/) · [Threads](https://www.threads.com/@ncueaul.ai.artist)

歡迎把製作方法改成自己的工作流程。案例歌曲、角色、插畫與成片僅供觀摩。使用外部生成工具時，請使用自己的帳號與額度。
