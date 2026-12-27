# 사이트의 K01·K02 계산을 node 로 불러 맞추고, 장부의 민원 통계에서 비중을 거꾸로 확인한다.
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT or not (Path(ROOT) / "site" / "assets").is_dir():
    print("사이트 소스가 없으면 ch24/out/ 출력을 읽는다")
    sys.exit(2)

JS = r"""
const fs=require('fs'),vm=require('vm'),path=require('path');
const R=process.env.AIPORT_ROOT, q=JSON.parse(fs.readFileSync(0,'utf8'));
let S; const sb={Intl,APUI:{mount:s=>{if(s.id===q.id)S=s}}}; sb.window=sb; sb.__LANG='ko'; vm.createContext(sb);
for (const f of ['in-engine.js','in-model.js','in-common.js','screens/'+q.id+'.js'])
  vm.runInContext(fs.readFileSync(path.join(R,'site','assets',f),'utf8'),sb);
const D={in_ledger:JSON.parse(fs.readFileSync(path.join(R,'site','data','in_ledger.json'),'utf8'))};
const c={D, W:360, charts:{table:()=>''}, hbars:()=>'',
  F:{n:(x,d)=>Number(x).toLocaleString('en-US',{maximumFractionDigits:d||0}), money:sb.APM.money,
     pct:(x,d)=>x===null?'-':(x*100).toFixed(d)+'%'}};
console.log(JSON.stringify(q.cases.map(o=>{ const v=Object.assign({},sb.APM.profile(),
  Object.fromEntries(S.inputs(D).map(d=>[d.id,d.value])),o); return S.calc(v,c).k.map(x=>x[1]); })));
"""


def screen(sid, cases):
    res = subprocess.run([os.environ.get("NODE", "node"), "-e", JS],
                         input=json.dumps({"id": sid, "cases": cases}),
                         capture_output=True, text=True, encoding="utf-8", check=True)
    return json.loads(res.stdout)


k1 = screen("K01", [{}, {"lim": 3, "el": 10}, {"lim": 3, "el": 40}])
for name, k in zip(("처음 값", "3년·10개월", "3년·40개월"), k1):
    print(f"K01 {name}: 남은 할 일 {k[0]}, 남은 개월 {k[1]}")
assert k1[1][1] == str(3 * 12 - 10)
for cl, of in ((1000, 700), (1000, 1200)):
    k = screen("K02", [{"cl": cl, "of": of}])[0]
    print(f"K02 청구 {cl} 제시 {of}: 차이 {k[0]}, 제시율 {k[1]}")

L = json.loads((Path(ROOT) / "site" / "data" / "in_ledger.json").read_text(encoding="utf-8"))
item = {x["id"]: x for x in L["items"]}
total, share = [], 0.0
for i in ("kr_cmp_nl", "kr_cmp_l"):
    n = item[i]["v"]
    pct = float(re.search(r"([\d.]+)%", item[i]["note"][0]).group(1))
    share += pct
    total.append(n / (pct / 100))
    print(f"{i}: {n:,}건, 메모의 비중 {pct}% -> 거꾸로 본 전체 금융민원 {n / (pct / 100):,.0f}건")
print(f"비중 합 {share:.1f}% / 장부의 보험 비중 {item['kr_cmp_share']['v']}%")
assert abs(share - item["kr_cmp_share"]["v"]) < 0.05
print(f"두 거꾸로 값의 차이 {abs(total[0] - total[1]) / total[0]:.2%}(반올림 범위)")
