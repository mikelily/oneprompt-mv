"""Offline routing test. Run from an installed my-mv folder."""
import argparse
import json
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument('kind', choices=['idea','lyrics','reference','audio','subtitled','logo','resume'])
args = p.parse_args()
root = Path(__file__).resolve().parent
prefs = json.loads((root/'settings.json').read_text())
for name in ['CHARACTER','IMAGE-QC','MUSIC','STORYBOARD','SCENE','PRONUNCIATION','RECOVERY','ANIMATION','LOOKS']:
    assert (root/'guides'/(name+'.md')).is_file(), name
steps = ['作詞','編曲','生成','選歌','定稿 WAV','核對時間','分鏡','角色設計','驗圖','動畫','合成','驗收']
start = dict(idea=0, lyrics=1, reference=0, audio=5, subtitled=5, logo=10)
route = ['讀取進度並驗證素材'] if args.kind=='resume' else steps[start[args.kind]:]
if args.kind=='reference':
    route.insert(0,'參考分析')
print(json.dumps(dict(steps=route,styles=prefs['styles'] if '生成' in route else [], level=prefs['level'],pause=prefs['pause_after']),ensure_ascii=False))
