"""in-engine.js의 F7을 node로 불러 파이썬 식과 여러 입력에서 맞춘다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root or not (Path(root) / "site" / "assets" / "in-engine.js").is_file():
    print("사이트 소스가 없으면 ch17/out/ 출력을 읽는다")
    sys.exit(2)
engine = Path(root) / "site" / "assets" / "in-engine.js"

# (아끼는 보험료, 더 지는 자기부담) — 화면의 3개 나라 예시와 경계 값
CASES = {
    "한국 예시(만원)": (6, 30),
    "미국 예시(US$)": (100, 500),
    "멕시코 예시(MX$)": (1000, 5000),
    "아낌이 더 큰 경우": (200, 500),
    "할인 없음": (0, 30),
    "보험료가 오름": (-4, 30),
    "자기부담 같음": (6, 0),
}
JS = """
const E = require(process.argv[1]), c = JSON.parse(process.argv[2]);
console.log(JSON.stringify(c.map(([a, b]) => E.F7(a, b))));
"""
node = os.environ.get("NODE", "node")
res = subprocess.run([node, "-e", JS, str(engine), json.dumps(list(CASES.values()))],
                     capture_output=True, text=True, encoding="utf-8", check=True)
js = json.loads(res.stdout)

print("경우 | 아끼는 보험료 ÷ 더 지는 자기부담 | F7 | 화면 p* 칸")
for (name, (d_prem, d_ded)), got in zip(CASES.items(), js):
    mine = d_prem / d_ded if d_ded > 0 else None
    assert got == mine
    # 화면은 F7이 null이거나 아끼는 보험료가 0 이하면 '—'를 적는다
    shown = "—" if got is None or not d_prem > 0 else f"{got:.1%}"
    print(f"  {name}: {d_prem} ÷ {d_ded} | {got} | {shown}")
print("node와 파이썬 값 일치:", len(js), "건")
