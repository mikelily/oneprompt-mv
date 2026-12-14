"""One local event ledger per production. No network or credential storage."""
import argparse
import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path

stages = ('brief','lyrics','arrangement','submit','listen','selected','download',
          'alignment','character','storyboard','illustration','motion','edit','qc','done')
kinds = ('work','service','user','pause')
def write(path, obj):
    with tempfile.NamedTemporaryFile('w', dir=path.parent, delete=False, encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
    os.replace(f.name, path)

def mark(log, stage, kind, now):
    if not log and stage != 'brief':
        raise ValueError('先從收到命題 brief 開始')
    if log and (log[-1]['stage']=='done' or now<log[-1]['time']):
        raise ValueError('紀錄已結束或時鐘倒退')
    if stage in ('brief','selected') and any(x['stage']==stage for x in log):
        raise ValueError('已記錄，請勿重設實驗起點或首次選曲時間')
    log.append(dict(stage=stage,kind=kind,time=now))

def stats(log):
    times = {}
    sums = dict.fromkeys(kinds,0.)
    for i,row in enumerate(log):
        times.setdefault(row['stage'],row['time'])
        if i:
            prev=log[i-1]
            sums[prev['kind']] += row['time']-prev['time']
    def span(a,b):
        return round(times[b]-times[a],2) if a in times and b in times else None
    return dict(brief_to_selected=span('brief','selected'),submit_to_selected=span('submit','selected'),
                total=span('brief','done'),seconds={k:round(v,2) for k,v in sums.items()},
                stages=[dict(stage=r['stage'],kind=r['kind'],elapsed=round(r['time']-log[0]['time'],2)) for r in log])

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='cmd',required=True)
    m=sub.add_parser('mark')
    m.add_argument('stage',choices=stages)
    m.add_argument('kind',choices=kinds,nargs='?',default='work')
    sub.add_parser('report')
    sub.add_parser('policy')
    args=p.parse_args()
    if args.cmd=='policy':
        prefs=json.loads(Path(__file__).with_name('settings.json').read_text())
        print(json.dumps(prefs['download'],ensure_ascii=False))
        return
    path=Path('timing.local.json')
    log=json.loads(path.read_text()) if path.exists() else []
    if args.cmd=='mark':
        now=datetime.now(timezone.utc)
        mark(log,args.stage,args.kind,now.timestamp())
        write(path,log)
        print(now.isoformat(),args.stage,args.kind)
    else:
        print(json.dumps(stats(log),ensure_ascii=False,indent=2))
if __name__=='__main__':
    main()
