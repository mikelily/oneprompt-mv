"""Build a project-local skill from this checkout without installing dependencies."""
import argparse, json, shutil, subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('project', type=Path)
parser.add_argument('--mode', choices=['quick','interview','advanced'], default='quick')
parser.add_argument('--extras', nargs='*', choices=sorted(p.stem for p in (root/'extensions').glob('*.md')),default=[])
parser.add_argument('--auto-wav-for', metavar='ACCOUNT', help='僅在該帳號已同意每件作品最多一次定稿下載時使用')
parser.add_argument('--experiment', action='store_true')
args = parser.parse_args()
dest = args.project.resolve()/'.agents/skills/my-mv'
if dest.exists():
    raise SystemExit('已有同名技能，保留原檔。請換新工作區。')
prefs = json.loads((root/'templates/settings.json').read_text())
prefs.update(mode=args.mode,extras=args.extras)
if args.auto_wav_for and args.auto_wav_for.strip():
    prefs['download'].update(policy='auto_selected',account=args.auto_wav_for.strip())
prefs['experiment']=args.experiment
dest.mkdir(parents=True)
for name in ['BUILD.md','SETUP.md','QUICKSTART.md','DIRECTOR.md']:
    shutil.copy(root/name,dest/name)
for name in ['templates','guides']:
    shutil.copytree(root/name,dest/name)
(dest/'extensions').mkdir()
for name in args.extras:
    shutil.copy(root/'extensions'/(name+'.md'),dest/'extensions')
(dest/'settings.json').write_text(json.dumps(prefs,ensure_ascii=False,indent=2))
(dest/'SKILL.md').write_text("""---
name: my-mv
description: 從一句靈感、參考素材或歌曲製作 MV，支援自動選歌、角色設計、分鏡、局部重剪與續作。
---
先讀 guides/SESSION.md，在收到題目時立即啟動計時。讀本目錄 settings.json、SETUP.md 與 BUILD.md。初次設定依已選模式完成，勿再重問。以 QUICKSTART.md 為快速模式預設，字幕合成優先使用 settings.json 的 subtitle_ffmpeg。按製作階段讀 guides 內相關文件和 DIRECTOR.md。僅啟用 extensions 內已選模組。每次先查作品 state.json，再建立或續作。作品資料放在使用者專案內，勿寫入技能目錄。導演筆記的作品連結只供原專案展示，不需要下載示範素材。
""")
print(dest)
for name in ['python3','ffmpeg','ffprobe']:
    print(name,shutil.which(name) or '缺少')
for binary in [shutil.which('ffmpeg'), shutil.which('ffmpeg-full'),
               '/usr/local/opt/ffmpeg-full/bin/ffmpeg','/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg']:
    if not binary or not Path(binary).is_file():
        continue
    result = subprocess.run([binary,'-hide_banner','-filters'],capture_output=True,text=True)
    if result.returncode == 0 and " subtitles " in result.stdout:
        prefs["subtitle_ffmpeg"] = str(binary)
        (dest/'settings.json').write_text(json.dumps(prefs,ensure_ascii=False,indent=2))
        print('字幕合成',binary)
        break
else:
    print('缺字幕濾鏡，保留外掛 SRT，先檢查其他可用合成工具。')
print('請由 AI 核對繁中字型、音訊、生圖及 Suno 可用權限與費用。')
shutil.copy(root/'tools/plan.py',dest/'plan.py')
shutil.copy(root/'tools/session.py',dest/'session.py')
