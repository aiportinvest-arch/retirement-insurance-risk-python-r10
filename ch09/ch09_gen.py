"""G04의 세대 참고 표를 장부에서 다시 만들고, 엔진 F3와 맞춘다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch09/out/ 출력을 읽는다")
    sys.exit(2)
site = Path(root) / "site"
NODE = os.environ.get("NODE", "node")
JS = ("const E=require(process.argv[1]);const c=JSON.parse(process.argv[2]);"
      "console.log(JSON.stringify(c.map(([f,...a])=>E[f](...a))))")


def engine(calls):
    args = [NODE, "-e", JS, str(site / "assets" / "in-engine.js"), json.dumps(calls)]
    return json.loads(subprocess.run(args, capture_output=True, text=True, check=True).stdout)


ledger = json.loads((site / "data" / "in_ledger.json").read_text(encoding="utf-8"))
items = {x["id"]: x for x in ledger["items"]}
ids = ["kr_med4_copay_ns", "kr_med5_copay_ns", "kr_med5_lim_ns", "kr_med5_cap_sev",
       "kr_med5_prem", "kr_oop_lo", "kr_oop_hi"]
print("장부 값(값, 단위, 상태, 기준일)")
for i in ids:
    x = items[i]
    print(f"  {i}: {x['v']} {x['unit']} {x['st']} {x['asof']}")

g4, g5 = items["kr_med4_copay_ns"]["v"] / 100, items["kr_med5_copay_ns"]["v"] / 100
lim = items["kr_med5_lim_ns"]["v"]
print()
print("비급여 진료비 -> 4세대 내 몫 / 5세대 비중증 내 몫 + 한도 넘는 몫")
for U in (500, 1000, 3000, 5000):
    a, b = engine([["F3", U, g4], ["F3", min(U, lim), g5]])
    over = max(0, U - lim)
    print(f"  {U:>5,}: {a:,.0f} / {b:,.0f} + {over:,.0f} = {b + over:,.0f}")

cap = items["kr_med5_cap_sev"]["v"]
print()
print("엔진 F3(5000, 0.5, 상한):", engine([["F3", 5000, 0.5, cap]])[0])
print("엔진 F3(5000, 0.3):", engine([["F3", 5000, 0.3]])[0])
