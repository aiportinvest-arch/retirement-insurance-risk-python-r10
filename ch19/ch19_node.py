"""F11을 node로 불러 시점별 환급률을 맞추고, 화면의 참고 유지율을 장부에서 읽는다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root or not (Path(root) / "site" / "data" / "in_ledger.json").is_file():
    print("사이트 소스가 없으면 ch19/out/ 출력을 읽는다")
    sys.exit(2)
engine = Path(root) / "site" / "assets" / "in-engine.js"
ledger = Path(root) / "site" / "data" / "in_ledger.json"

JS = """
const E = require(process.argv[1]), rows = JSON.parse(process.argv[2]);
console.log(JSON.stringify(rows.map(([sv, paid]) => E.F11(sv, paid))));
"""
YEARS = [1, 2, 3, 5, 7, 10]
BASE = [0, 150, 430, 950, 1550, 2450]            # 화면 예시(가상)
node = os.environ.get("NODE", "node")

print("나라 판 배수에 따른 3년 환급률(월 20 x 배수, 환급금 x 배수)")
for name, k in (("한국", 1), ("미국", 10), ("멕시코", 100)):
    rows = [[sv * k, 20 * k * 12 * y] for y, sv in zip(YEARS, BASE)]
    rows.append([100, 0])                          # 납입 0인 경계
    res = subprocess.run([node, "-e", JS, str(engine), json.dumps(rows)],
                         capture_output=True, text=True, encoding="utf-8", check=True)
    js = json.loads(res.stdout)
    for (sv, paid), got in zip(rows, js):
        assert got == (sv / paid if paid > 0 else None)
    print(f"  {name}: {js[2]:.4f}, 납입 0이면 {js[-1]}")

items = json.loads(ledger.read_text(encoding="utf-8"))["items"]
keep = next(x for x in items if x["id"] == "kr_keep_whole25")
print(f"장부: {keep['t'][0]}")
print(f"  {keep['v']}{keep['unit']} (기준 {keep['asof']}, 상태 {keep['st']}, {keep['note'][0]})")
print(f"  25회차까지 남지 않은 몫 = 100 - {keep['v']} = {100 - keep['v']:.1f}%")
