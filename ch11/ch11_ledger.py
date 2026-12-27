"""11장 (b): 장부의 의무 최소를 읽고, 사이트 엔진(F4·F14)과 파이썬 값을 맞춘다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root or not Path(root).is_dir():
    print("사이트 소스가 없으면 ch11/out/ 출력을 읽는다")
    sys.exit(2)
SITE = Path(root) / "site"
NODE = os.environ.get("NODE", "node")

ledger = json.loads((SITE / "data" / "in_ledger.json").read_text(encoding="utf-8"))
items = {x["id"]: x for x in ledger["items"]}
print("장부 항목")
for key in ("kr_auto_pd", "kr_auto_bi1"):
    x = items[key]
    print("  %-12s 값=%s %s 상태=%s" % (key, x["v"], x["unit"], x["st"]))

# 가상 사고 (만원)
CASES = [(4500, 2000), (25000, 2000), (25000, 20000), (1500, 2000)]
JS = (
    "const E=require(process.argv[1]);"
    "const c=JSON.parse(process.argv[2]);"
    "console.log(JSON.stringify(c.map(([a,b])=>[E.F4(a,b),E.F14(E.F4(a,b),380)])))"
)
out = subprocess.run(
    [NODE, "-e", JS, str(SITE / "assets" / "in-engine.js"), json.dumps(CASES)],
    capture_output=True, text=True, encoding="utf-8", check=True,
).stdout
site = json.loads(out)

print()
print("%8s %8s %10s %10s %6s" % ("손해", "한도", "파이썬", "엔진F4", "개월"))
same = True
for (loss, lim), (f4, months) in zip(CASES, site):
    mine = max(0, loss - lim)
    same = same and mine == f4 and abs(mine / 380 - months) < 1e-9
    print("%8d %8d %10d %10d %6.1f" % (loss, lim, mine, f4, months))
print("파이썬과 엔진 일치:", same)

mand = items["kr_auto_pd"]["v"]
print("의무 최소(대물)만 있을 때 손해 4500 의 내 몫:", max(0, 4500 - mand))
if items["kr_auto_bi1"]["v"] is None:
    print("대인배상I: 장부 값이 비어 있어 계산에 넣지 않음")
