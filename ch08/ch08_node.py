"""폭포 끝의 두 숫자(F14, F14e)를 사이트 엔진으로 계산해 파이썬과 맞춘다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch08/out/ 출력을 읽는다")
    sys.exit(2)
engine_js = Path(root) / "site" / "assets" / "in-engine.js"
NODE = os.environ.get("NODE", "node")
JS = ("const E=require(process.argv[1]);const c=JSON.parse(process.argv[2]);"
      "console.log(JSON.stringify(c.map(([f,...a])=>E[f](...a))))")


def engine(calls):
    args = [NODE, "-e", JS, str(engine_js), json.dumps(calls)]
    return json.loads(subprocess.run(args, capture_output=True, text=True, check=True).stdout)


EXP, EF = 380, 1500
cases = [("처음 값", 680), ("일 못함 6개월", 1880), ("의료비 줄 없음", 1000),
         ("진료비 5,000·최대 300", 900)]
calls = []
for _, mine in cases:
    calls += [["F14", mine, EXP], ["F14e", EF, mine]]
out = engine(calls)

ok = 0
for i, (name, mine) in enumerate(cases):
    m, c = out[2 * i], out[2 * i + 1]
    ok += abs(m - mine / EXP) < 1e-9 and abs(c - EF / mine) < 1e-9
    print(f"{name}: 내 몫 {mine:,}만원, {m:.1f}개월, 비상자금 {c:.0%}")
print(f"파이썬 나눗셈과 일치 {ok}/{len(cases)}")
