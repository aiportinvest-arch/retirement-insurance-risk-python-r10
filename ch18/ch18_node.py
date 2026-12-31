"""in-engine.js의 F10을 node로 불러 파이썬 합과 맞추고, 엔진 시험 값을 확인한다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root or not (Path(root) / "site" / "assets" / "in-engine.js").is_file():
    print("사이트 소스가 없으면 ch18/out/ 출력을 읽는다")
    sys.exit(2)
engine = Path(root) / "site" / "assets" / "in-engine.js"
saved = Path(root) / "site" / "data" / "in_tests.json"

JS = """
const E = require(process.argv[1]), c = JSON.parse(process.argv[2]);
console.log(JSON.stringify(c.map(([d, r, m]) => E.F10(d, r, m))));
"""
# (월 차액, 연 수익률, 개월) — 화면의 3개 나라 처음 값과 낮은 쪽 가정
CASES = [(22, 0.04, 240), (22, -0.02, 240), (22, 0.0, 240), (360, 0.04, 240),
         (2700, 0.04, 240), (22, 0.04, 120), (22, 0.04, 360)]
node = os.environ.get("NODE", "node")
res = subprocess.run([node, "-e", JS, str(engine), json.dumps(CASES)],
                     capture_output=True, text=True, encoding="utf-8", check=True)
js = json.loads(res.stdout)

print("월 차액 | 연 수익률 | 개월 | node | 파이썬")
for (diff, r, months), got in zip(CASES, js):
    mine = 0.0
    for k in range(months):
        mine += diff * (1 + r / 12) ** (months - k)
    assert abs(got - mine) < 1e-6 * max(1.0, mine)
    print(f"  {diff:>5} | {r:+.0%} | {months} | {got:>12,.2f} | {mine:>12,.2f}")

tests = json.loads(saved.read_text(encoding="utf-8"))
for t in tests["tests"]:
    if t["name"][0].startswith("F10"):
        print("저장된 시험:", t["name"][0])
        print(f"  기대 {t['exp']:,} / 얻음 {t['got']:,.2f} / 통과 {t['ok']}")
print(f"시험 {tests['n']}건 가운데 실패 {tests['fail']}건")
