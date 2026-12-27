"""14장 (b): 장부의 지원율로 지원 뒤 보험료를 내고, 엔진 F4·F14와 맞춘다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root or not Path(root).is_dir():
    print("사이트 소스가 없으면 ch14/out/ 출력을 읽는다")
    sys.exit(2)
SITE = Path(root) / "site"
NODE = os.environ.get("NODE", "node")

ledger = json.loads((SITE / "data" / "in_ledger.json").read_text(encoding="utf-8"))
items = {x["id"]: x for x in ledger["items"]}
TIERS = [("일반", "kr_storm_sub"), ("차상위", "kr_storm_sub_np"), ("수급자", "kr_storm_sub_rc")]
PREMIUM = 20  # 가상 총 보험료(연, 만원)

print("총 보험료 %d 만원(가상)" % PREMIUM)
for name, key in TIERS:
    x = items[key]
    mine = PREMIUM * (1 - x["v"] / 100)
    print("  %-4s 지원 %4.1f%% (%s, %s) -> 내 보험료 %.1f" % (name, x["v"], x["st"], x["asof"], mine))

take = items["kr_storm_take"]
print("주택 가입률 %.1f%% (%s, %s)" % (take["v"], take["st"], take["asof"]))

# 지원율이 달라져도 받는 돈 계산에는 들어가지 않는다
JS = (
    "const E=require(process.argv[1]);"
    "const m=E.F4(5000,Number(process.argv[2]));"
    "console.log(JSON.stringify([m,E.F14(m,380)]))"
)
print()
print("%6s %6s %6s %6s" % ("한도", "파이썬", "F4", "개월"))
same = True
for limit in (0, 2000, 5000, 9000):
    out = subprocess.run(
        [NODE, "-e", JS, str(SITE / "assets" / "in-engine.js"), str(limit)],
        capture_output=True, text=True, encoding="utf-8", check=True,
    ).stdout
    f4, months = json.loads(out)
    mine = max(0, 5000 - limit)
    same = same and mine == f4
    print("%6d %6d %6d %6.1f" % (limit, mine, f4, months))
print("파이썬과 엔진 일치:", same)
