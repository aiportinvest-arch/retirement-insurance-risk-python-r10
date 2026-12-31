"""장부의 업계 손해율로 V04 참고 칸을 다시 계산하고 엔진 F13, F9와 맞춘다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch10/out/ 출력을 읽는다")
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
be = items["kr_med_be"]["v"]
ids = ["kr_med_lr_2025", "kr_med_lr_2024", "kr_med_lr_g1", "kr_med_lr_g2",
       "kr_med_lr_g3", "kr_med_lr_g4"]
out = engine([["F13", items[i]["v"] / 100, be / 100] for i in ids])
print(f"목표 = 손익분기 {be}% (상태 {items['kr_med_be']['st']})")
ok = 0
for i, js in zip(ids, out):
    v = items[i]["v"]
    ok += abs(js - (v / be - 1)) < 1e-9
    print(f"  {i.split("_")[-1]:>5}: 손해율 {v:6.1f}% -> {js:+.1%} ({items[i]['st']}, {items[i]['asof']})")
print(f"파이썬과 일치 {ok}/{len(ids)}")

h = items["kr_med_hike_2026"]["v"]
print()
print(f"2026 평균 인상률 {h}% -> 5년 주기 갱신 한 번 {(1 + h / 100) ** 5 - 1:.1%}")
print("엔진 F9(36, 5, 0.4, 20):", round(engine([["F9", 36, 5, 0.4, 20]])[0], 2))
print("엔진 F13(1.01, 0.85):", f"{engine([['F13', 1.01, 0.85]])[0]:.4f}")
