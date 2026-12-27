"""12장 (b): 장부의 무보험 비율로 기대 노출을 내고 사이트 엔진 F15와 맞춘다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root or not Path(root).is_dir():
    print("사이트 소스가 없으면 ch12/out/ 출력을 읽는다")
    sys.exit(2)
SITE = Path(root) / "site"
NODE = os.environ.get("NODE", "node")

ledger = json.loads((SITE / "data" / "in_ledger.json").read_text(encoding="utf-8"))
items = {x["id"]: x for x in ledger["items"]}
KEYS = [("us_um_wy", "와이오밍"), ("us_um", "전국"), ("us_um_dc", "DC")]
rates = [(name, items[k]["v"], items[k]["st"], items[k]["asof"]) for k, name in KEYS]
LOSSES = [10000, 50000]  # 가상 손해 (US$)

JS = (
    "const E=require(process.argv[1]);"
    "const a=JSON.parse(process.argv[2]);"
    "console.log(JSON.stringify(a.map(([r,l])=>E.F15(r,l))))"
)
pairs = [(r / 100, l) for _, r, _, _ in rates for l in LOSSES]
out = subprocess.run(
    [NODE, "-e", JS, str(SITE / "assets" / "in-engine.js"), json.dumps(pairs)],
    capture_output=True, text=True, encoding="utf-8", check=True,
).stdout
site = json.loads(out)

print("%-6s %6s %-5s %5s %8s %8s" % ("구분", "비율%", "상태", "기준", "손해", "기대"))
i, same = 0, True
for name, rate, state, asof in rates:
    for loss in LOSSES:
        mine = rate / 100 * loss
        same = same and abs(mine - site[i]) < 1e-6
        print("%-6s %6.1f %-5s %5s %8d %8.0f" % (name, rate, state, asof, loss, mine))
        i += 1
print("파이썬과 엔진 F15 일치:", same)

lo, hi = rates[0][1], rates[-1][1]
print("가장 높은 곳 / 가장 낮은 곳: %.2f배" % (hi / lo))
