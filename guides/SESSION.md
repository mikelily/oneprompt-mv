# 一首歌只取一次定稿

在讀者本機的技能目錄保存偏好。在作品資料夾執行下列指令，將 SESSION 換成已安裝的 session.py 路徑。不要把設定、私人識別資訊或音檔簽名網址提交到版本庫。

## 下載

用 python3 SESSION policy 查看帳號、格式、每件作品的上限。只有當本人明確同意該帳號，才可在安裝時加 --auto-wav-for "帳號名稱"，或在既有 settings.json 設 download.policy 為 auto_selected 並填 account。可隨時改回 ask。它只記錄本人意願，不能代替服務端確認。

1. 先查本機檔案、音軌 ID、SHA256 和既有下載紀錄。已驗收的音檔直接沿用。僅本人帳號且作品內已選定的單一音軌可自動取 WAV，不動其他候選。帳號不符、權限不明先停。
2. 記下 pending 和音軌 ID，第一次呼叫 audio-download 指定 wav 且不帶 confirm。若 processing，依服務規定等待並查同一筆，未知結果先對帳。若 requires_credit，說明將使用的額度。服務要求本次同意時，等待使用者對本次回覆確認，才帶 confirm=true。未獲同意不可繞過、改格式再扣或自動加購。
3. 每首定稿最多一個下載額度。失敗可由本人提供同曲音檔。替代 MP3 要先獲同意。以 ffprobe 核對容器、聲軌和時長，記錄 ID、檔名、額度及 SHA256，驗收才進對時。中斷保留進度，允許先做無相依工作的部分。

## 計時與實驗

每次在該作品目錄由一位執行者依序記錄。收到命題就執行 python3 SESSION mark brief。每次切換用 python3 SESSION mark 階段 分類。依實際進度取用 brief、lyrics、arrangement、submit、listen、selected、download、alignment、character、storyboard、illustration、motion、edit、qc、done。首筆生歌請求前記 submit，決定最終曲目當下記 selected。續作不重設起點。多首分開資料夾。

分類代表從此刻到下一個標記的主要活動。work 為創作與本機處理的牆鐘時間，service 為等外部服務，user 為等待授權，pause 為暫停。並行工作只計一次，不當成模型純推理秒數。例：送出第一款前 mark submit service，回來後 mark listen work，選定後 mark selected，等下載時 mark download service，等待確認則 mark download user。完成時 mark done。

一般模式回報總時長與採用款。實驗加 --experiment，另以 python3 SESSION report 匯出相對秒數。保留原命題、程式版本、可驗證的模型與推理設定、生成次數、候選數、重試、實際額度與中斷原因。未知填未核實。分享版僅列必要統計，移除帳號、ID、路徑、權杖和私人參考圖，不自動上傳。不同版次、服務排隊及生成隨機性都可能影響成績。
