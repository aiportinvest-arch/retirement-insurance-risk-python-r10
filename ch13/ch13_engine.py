"""13장 (b): 사이트 엔진 F5·F6 과 파이썬 재구현을 격자에서 맞춘다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root or not Path(root).is_dir():
    print("사이트 소스가 없으면 ch13/out/ 출력을 읽는다")
    sys.exit(2)
SITE = Path(root) / "site"
NODE = os.environ.get("NODE", "node")


def payout(value, insured, loss, r):
    if value <= 0 or insured <= 0:
        return 0
    if insured >= r * value:
        return min(loss, insured)
    return min(insured, loss * insured / (r * value))


grid = [(v, i, l, r)
        for v in (0, 20000, 30000)
        for i in (0, 5000, 15000, 24000, 30000, 36000)
        for l in (0, 1000, 5000, 30000, 45000)
        for r in (0.8, 1.0)]
JS = (
    "const E=require(process.argv[1]);"
    "const g=JSON.parse(process.argv[2]);"
    "console.log(JSON.stringify({f5:g.map(a=>E.F5(...a)),"
    "f6:E.F6(3000,[10000,10000]),d:E.F5(30000,15000,5000)}))"
)
out = subprocess.run(
    [NODE, "-e", JS, str(SITE / "assets" / "in-engine.js"), json.dumps(grid)],
    capture_output=True, text=True, encoding="utf-8", check=True,
).stdout
res = json.loads(out)
bad = [g for g, s in zip(grid, res["f5"]) if abs(payout(*g) - s) > 1e-6]
print("F5 비교 %d건, 불일치 %d건" % (len(grid), len(bad)))
print("기준을 빼고 부르면(기본값) F5(30000,15000,5000) =", round(res["d"]))

# 화재 한 건의 예시: 내 집 10000, 이웃 3000
home = payout(30000, 15000, 10000, 0.8)
liab = res["f6"]["paid"]
mine = 10000 + 3000 - home - liab
print("주택 %d + 배상 %d, 내 몫 %d" % (home, liab, mine))
print("배상책임 줄별 분담:", [round(x) for x in res["f6"]["shares"]])

ledger = json.loads((SITE / "data" / "in_ledger.json").read_text(encoding="utf-8"))
x = next(i for i in ledger["items"] if i["id"] == "kr_fire_80")
print("장부 kr_fire_80: %s%s 상태=%s" % (x["v"], x["unit"], x["st"]))
