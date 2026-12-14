# 給 AI 的任務書

只在明確要求建立時安裝。讀 SETUP.md，先完成兩個入口選擇。使用專案現有 Python 3 與 FFmpeg，禁止重裝已可用工具。執行 python3 tools/install.py 作品目錄，按選擇加 --mode quick、interview 或 advanced，選配例如 --extras PODCAST SHORTS。檢查新技能並完成偏好。沒有 Python 時也可手動複製同等規則為專案技能。缺媒體工具時說明用途與替代方案。檢查繁中字型、字幕濾鏡、看圖、聽音訊、生圖、Suno 和下載權限，勿假稱已連線。

## 每首作品

1. 讀 QUICKSTART.md 與 settings.json，依輸入跳過已完成階段。已選擴充依名稱載入。先讀 guides/RECOVERY.md，建立進度與成本估算。
2. 音樂讀 guides/MUSIC.md 和 guides/PRONUNCIATION.md。鎖定音檔後依同版字幕、詞級時間或本機語音辨識對時，核對首尾、每次副歌、漏唱與重唱，標出不確定處。
3. 讀 guides/STORYBOARD.md、CHARACTER.md、SCENE.md、IMAGE-QC.md（均在 guides）。先完成角色與連戲規劃，每鏡帶入參考圖，通過驗收才剪輯。
4. 讀 DIRECTOR.md、guides/ANIMATION.md。先試代表鏡，再低解析試剪。核對每個轉場、最長字幕、繁中字、頭尾與黑幀。ffprobe 量聲畫時長差，不能多於一幀。用 ffmpeg -v error -xerror -i final.mp4 -f null - 完整解碼。
5. 本機交付 MP4、正式 SRT、鏡表與製作報告。列選曲理由、候選數、圖數、鏡數、動畫、已知額度、問題、版本和檔案位置。保留乾淨畫面及分層重製能力，不自動發布。

首次建立後只做計畫測試。靈感從作詞開始、音檔與 SRT 從核時分鏡開始、換 Logo 只合成。回報安裝路徑和缺項。若未載入，重開作品專案後叫用 $my-mv。

## 離線檢查

在技能目錄用 python3 plan.py idea、python3 plan.py subtitled、python3 plan.py logo 確認入口。這只列計畫，實際製作由讀者的 AI 執行。選畫風先讀 guides/LOOKS.md。參考資料載於 templates/continuity.json、templates/shots.csv 和 templates/state.json。若不使用安裝程式，請按 tools/install.py 的檔案清單與 SKILL.md 內容手動建立相同目錄。

合成前先試一句繁中並擷取中間幀。即使工具成功結束，若顯示空框，請查本機可用繁中字型，把字型檔連結到私人工程 fonts/，以 subtitles=demo.srt:fontsdir=fonts:force_style='Fontname=Heiti TC' 試排（請替換實際家族名）。確認字形後才整片輸出，不散布系統字型。

## 領取音檔與製作時間

讀 [下載與計時](guides/SESSION.md)。依 SETUP.md 決定是否加 --auto-wav-for 和 --experiment，未授權不開自動下載。安裝後從首次命題開始逐階段標記，選曲後先取得定稿，再對時。報告分開列命題到選曲、首筆生成到選曲、完整製作與等待時間。
