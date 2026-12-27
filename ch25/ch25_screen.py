# 사이트의 K03 계산을 node 로 불러 예시 값과 내 값 보기를 확인한다.
import json
import os
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT or not (Path(ROOT) / "site" / "assets").is_dir():
    print("사이트 소스가 없으면 ch25/out/ 출력을 읽는다")
    sys.exit(2)

JS = r"""
const fs=require('fs'),vm=require('vm'),path=require('path');
const A=path.join(process.env.AIPORT_ROOT,'site','assets'), q=JSON.parse(fs.readFileSync(0,'utf8'));
let S; const sb={Intl,APUI:{mount:s=>S=s}}; sb.window=sb; sb.__LANG='ko'; vm.createContext(sb);
for (const f of ['in-engine.js','in-model.js','in-common.js','screens/K03.js'])
  vm.runInContext(fs.readFileSync(path.join(A,f),'utf8'),sb);
const c={D:{}, W:360, charts:{table:()=>'', line:()=>''}, F:{n:x=>String(x), money:sb.APM.money}};
console.log(JSON.stringify(q.map(o=>{ const v=Object.assign({},sb.APM.profile(),
  Object.fromEntries(S.inputs({},o).map(d=>[d.id,d.value])),o); return S.calc(v,c).k.map(x=>x[1]); })));
"""

mine = {"mode": "mine", "d0": 20260301, "d1": 20260530, "wp": 90, "rp": 365, "rr": 50, "amt": 2000}
cases = [{}, {"mode": "ex"}, {"mode": "ex", "xd1": 20260301}, mine,
         {**mine, "d1": 20260531}, {**mine, "d1": 20260228}, {**mine, "d1": 20260230}]
res = subprocess.run([os.environ.get("NODE", "node"), "-e", JS], input=json.dumps(cases),
                     capture_output=True, text=True, encoding="utf-8", check=True)
names = ["내 값(빈 칸)", "예시", "예시·진단 20260301", "내 값 90일째", "내 값 91일째",
         "내 값·가입 전", "내 값·없는 날짜"]
for name, k in zip(names, json.loads(res.stdout)):
    print(f"{name}: 비율 {k[0]}, 금액 {k[1]}, 지난 날 {k[2]}, 전액까지 {k[3]}")
print("파이썬 지난 날(20260301 -> 20260530):", (date(2026, 5, 30) - date(2026, 3, 1)).days)
