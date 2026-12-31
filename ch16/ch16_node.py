"""사이트의 예시 가구와 F14를 node로 불러, 선 아래 줄을 파이썬 판정과 맞춘다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root or not (Path(root) / "site" / "assets" / "in-engine.js").is_file():
    print("사이트 소스가 없으면 ch16/out/ 출력을 읽는다")
    sys.exit(2)
assets = Path(root) / "site" / "assets"

JS = """
const path = require("path"), dir = process.argv[1];
global.window = globalThis;
const E = require(path.join(dir, "in-engine.js"));
require(path.join(dir, "in-model.js"));
const P = APM.profile(), out = {ef: P.ef, exp: P.exp, rows: [], by: {}};
APM.policies(P).forEach(p => out.rows.push([p.i, APM.RN[p.risk], p.amt, p.prem, p.kind]));
for (const sh of [100, 80, 50, 0]) {
  const line = P.ef * sh / 100;
  out.by[sh] = [line, E.F14(line, P.exp),
    APM.policies(P).filter(p => p.amt > 0 && p.amt <= line).map(p => p.i)];
}
console.log(JSON.stringify(out));
"""
node = os.environ.get("NODE", "node")
res = subprocess.run([node, "-e", JS, str(assets)], capture_output=True, text=True,
                     encoding="utf-8", check=True)
d = json.loads(res.stdout)

print(f"예시 가구: 비상자금 {d['ef']:,}만원, 월 지출 {d['exp']}만원")
print("가입 내역(줄, 위험, 가입금액, 월 보험료, 종류)")
for i, risk, amt, prem, kind in d["rows"]:
    print(f"  {i:>2} {risk:<8} {amt:>6,} {prem:>5} {kind}")

print("몫(%) | 선 | F14(개월) | 선 아래 줄(node / 파이썬)")
for share, (line, months, ids) in sorted(d["by"].items(), key=lambda kv: -int(kv[0])):
    mine = [r[0] for r in d["rows"] if 0 < r[2] <= d["ef"] * int(share) / 100]
    assert ids == mine
    assert abs(months - d["ef"] * int(share) / 100 / d["exp"]) < 1e-12
    print(f"  {share:>3} | {line:>6,.0f} | {months:.2f} | {ids} / {mine}")

only = [r for r in d["rows"] if r[0] in d["by"]["100"][2]]
for i, risk, amt, prem, kind in only:
    print(f"{i}번 줄: 가입금액 {amt:,}만원, 연 보험료 {prem * 12:,}만원, 종류 {kind}")
    print(f"  가입금액 ÷ 연 보험료 = {amt / (prem * 12):.1f}배")
