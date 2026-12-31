"""사이트 엔진의 F2를 node로 불러 파이썬 식과 맞춘다. 저장된 시험 결과의 F2 줄도 읽는다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch06/out/ 출력을 읽는다")
    sys.exit(2)
site = Path(root) / "site"
NODE = os.environ.get("NODE", "node")
JS = ("const E=require(process.argv[1]);const c=JSON.parse(process.argv[2]);"
      "console.log(JSON.stringify(c.map(([f,...a])=>E[f](...a))))")


def engine(calls):
    args = [NODE, "-e", JS, str(site / "assets" / "in-engine.js"), json.dumps(calls)]
    return json.loads(subprocess.run(args, capture_output=True, text=True, check=True).stdout)


def f2(lump, exp, treat=0, repl=0):
    d = exp + treat - repl
    return lump / d if d > 0 else None


cases = [(3000, 380, 0, 0), (3000, 300, 100, 120), (3000, 380, 100, 120),
         (3000, 380, 0, 250), (1000, 100, 0, 200)]
js = engine([["F2", *c] for c in cases])
print("일시금, 지출, 치료비, 대체소득 -> 엔진 F2 / 파이썬")
ok = 0
for c, a in zip(cases, js):
    b = f2(*c)
    same = a == b if a is None or b is None else abs(a - b) < 1e-9
    ok += same
    sa = "null" if a is None else f"{a:.4f}"
    sb = "None" if b is None else f"{b:.4f}"
    print(f"  {c} -> {sa} / {sb}")
print(f"일치 {ok}/{len(cases)}")

tests = json.loads((site / "data" / "in_tests.json").read_text(encoding="utf-8"))
print()
print(f"저장된 시험 {tests['n']}건 가운데 실패 {tests['fail']}건, F2 줄:")
for t in tests["tests"]:
    if t["name"][0].startswith("F2"):
        print(f"  {t['name'][0]} | 기대 {t['exp']} 계산 {t['got']} 통과 {t['ok']}")
