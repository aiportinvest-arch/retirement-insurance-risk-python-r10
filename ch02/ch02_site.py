# 공용 입력 상자(in-model.js)를 node 로 불러 예시 가구의 합계를 파이썬과 맞춘다
import json, os, subprocess, sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root or not Path(root).is_dir():
    print("사이트 소스가 없으면 ch02/out/ 출력을 읽는다"); sys.exit(2)
JS = r"""
const path = require('path'), R = process.argv[1]; global.window = global;
require(path.join(R, 'site/assets/in-model.js'));
const out = {};
for (const c of ['ko', 'en', 'mx']) {
  const d = APM.CC[c].d, P = APM.policies(d);
  out[c] = { unit: APM.CC[c].unit, inc: d.inc, fam: d.fam, ann: APM.annualPremium(d),
    rows: P.map(p => [p.risk, p.who, p.amt, p.prem, p.kind, p.ren]) };
}
out.keys = APM.POLKEYS.length; out.ren = APM.renOpts().map(x => +x[0]);
console.log(JSON.stringify(out));
"""
res = subprocess.run([os.environ.get("NODE", "node"), "-e", JS, root],
                     capture_output=True, text=True, encoding="utf-8", check=True)
s = json.loads(res.stdout)
print(f"가입 내역 칸 {s['keys']}개, 갱신 주기 선택지 {s['ren']}")
for c in ("ko", "en", "mx"):
    a = s[c]
    ann = sum(r[3] for r in a["rows"]) * 12
    sav = sum(r[3] for r in a["rows"] if r[4] == "sav") * 12
    zero = sum(1 for r in a["rows"] if not r[2] > 0)
    assert abs(ann - a["ann"]) < 1e-9
    print(f"[{c}] 단위 {a['unit']} 가족 {a['fam']} 줄 {len(a['rows'])} 연 {ann:,.1f} "
          f"소득 대비 {ann / (a['inc'] * 12):.1%} 저축성 {sav:,.0f} 금액 모름 {zero}줄")
print("ko 갱신 주기별 줄 수:", end=" ")
ren = [r[5] for r in s["ko"]["rows"]]
print(", ".join(f"{n}년 {ren.count(n)}" if n else f"비갱신 {ren.count(n)}"
                for n in sorted(set(ren))))
