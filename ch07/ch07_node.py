"""G05가 부르는 F14, F14e를 node로 불러 파이썬 나눗셈과 맞춘다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch07/out/ 출력을 읽는다")
    sys.exit(2)
engine_js = Path(root) / "site" / "assets" / "in-engine.js"
NODE = os.environ.get("NODE", "node")
JS = ("const E=require(process.argv[1]);const c=JSON.parse(process.argv[2]);"
      "console.log(JSON.stringify(c.map(([f,...a])=>E[f](...a))))")


def engine(calls):
    args = [NODE, "-e", JS, str(engine_js), json.dumps(calls)]
    return json.loads(subprocess.run(args, capture_output=True, text=True, check=True).stdout)


def show(x, pct=False):
    if x is None:
        return "null"
    return f"{x:.0%}" if pct else f"{x:.1f}"


EXP, EF = 380, 1500  # 화면의 예시 가구와 같은 가상 값(만원)
rows = []
for ben in (0, 5, 10, 15):
    mine = max(0, 15 - ben) * 720
    rows.append((ben, mine))
calls = []
for _, mine in rows:
    calls += [["F14", mine, EXP], ["F14e", EF, mine]]
out = engine(calls)

print("일당, 내 몫 -> 월 지출 개월 수, 비상자금 비율 (엔진 / 파이썬)")
ok = 0
for i, (ben, mine) in enumerate(rows):
    m, c = out[2 * i], out[2 * i + 1]
    pm, pc = mine / EXP, (EF / mine if mine > 0 else None)
    same = abs(m - pm) < 1e-9 and (c is None and pc is None or abs(c - pc) < 1e-9)
    ok += same
    print(f"  {ben:>2}, {mine:>6,} -> {show(m)} / {show(pm)} , {show(c, True)} / {show(pc, True)}")
print(f"일치 {ok}/{len(rows)}")
print()
print("월 지출이 0이면:", show(engine([["F14", 3600, 0]])[0]))
print("내 몫이 0이면 비상자금 비율:", show(engine([["F14e", EF, 0]])[0]))
