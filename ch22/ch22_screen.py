# 사이트의 C05 계산 함수를 node 로 직접 불러 파이썬 식과 맞춘다(화면 그리기는 빈 함수로 대신).
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT or not (Path(ROOT) / "site" / "assets").is_dir():
    print("사이트 소스가 없으면 ch22/out/ 출력을 읽는다")
    sys.exit(2)

JS = r"""
const fs=require('fs'),vm=require('vm'),path=require('path');
const A=path.join(process.env.AIPORT_ROOT,'site','assets'), q=JSON.parse(fs.readFileSync(0,'utf8'));
let S; const sb={Intl,APUI:{mount:s=>S=s}}; sb.window=sb; sb.__LANG='ko'; vm.createContext(sb);
for (const f of ['in-engine.js','in-model.js','in-common.js','screens/C05.js'])
  vm.runInContext(fs.readFileSync(path.join(A,f),'utf8'),sb);
const c={D:{}, W:360, charts:{table:()=>''}, hbars:()=>'', F:{n:x=>String(x), money:sb.APM.money}};
const out=q.map(over=>{ const P=sb.APM.profile();
  const v=Object.assign({},P,Object.fromEntries(S.inputs().map(d=>[d.id,d.value])),over);
  return S.calc(v,c).k.map(x=>x[1]); });
const X=sb.APC.matrix(sb.APM.profile());
console.log(JSON.stringify({k:out, premium:sb.APM.annualPremium(sb.APM.profile())/12,
  auto:X.rows.find(r=>r.risk==='auto').cells.hh}));
"""

cases = [{}, {"po": 300, "fx": 1400},
         {"po": 300, "fx": 1400, "w_med": "h1", "w_death": "b", "w_auto": "o0", "w_home": "h1"}]
res = subprocess.run([os.environ.get("NODE", "node"), "-e", JS], input=json.dumps(cases),
                     capture_output=True, text=True, encoding="utf-8", check=True)
R = json.loads(res.stdout)
hm = R["premium"]
print(f"예시 가구의 월 보험료 합: {hm:.1f}만원")
for case, k in zip(cases, R["k"]):
    print("입력", json.dumps(case, ensure_ascii=False))
    print("  화면:", " | ".join(k))
    if case.get("fx"):
        py = hm + case["po"] * case["fx"] / 10000
        print(f"  파이썬 합: {py:.1f}만원")
        assert k[0] == f"{py:.1f}만원"
a = R["auto"]
print(f"행렬(I02)의 자동차 칸: {a['st']}, 근거={a['from']}, 금액={a['sum']:,.0f}만원")
print("C05 의 자동차 처음 값: 계약 없음(가입 내역 줄이 없기 때문)")
assert a["st"] == "cov" and R["k"][0][2] == "1 / 6"
