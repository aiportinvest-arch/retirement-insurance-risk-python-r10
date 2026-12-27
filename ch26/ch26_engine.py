# 엔진 함수 F1~F15 를 파이썬으로 다시 쓰고, node 로 부른 사이트 값과 나란히 맞춘다.
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT or not (Path(ROOT) / "site" / "assets" / "in-engine.js").is_file():
    print("사이트 소스가 없으면 ch26/out/ 출력을 읽는다")
    sys.exit(2)


def pv(m, n, annual):
    i = annual / 12
    return m * n if i == 0 else m * (1 - (1 + i) ** -n) / i


# (이름, 파이썬 값, 사이트 함수, 인자)
CASES = [
    ("F1", max(0, 50000 - 20000 - pv(60, 240, 0.02)), "F1", [50000, 20000, pv(60, 240, 0.02)]),
    ("F2", 3000 / (300 + 100 - 120), "F2", [3000, 300, 100, 120]),
    ("F3", min(5000 * 0.5, 500), "F3", [5000, 0.5, 500]),
    ("F4", max(0, 4500 - 2000), "F4", [4500, 2000]),
    ("F5", 10000 * 20000 / (0.8 * 40000), "F5", [40000, 20000, 10000]),
    ("F7", 100 / 500, "F7", [100, 500]), ("F8", 0.002 * 10000 / 40, "F8", [0.002, 10000, 40]),
    ("F9", sum(36 * 1.4 ** (y // 5) for y in range(20)), "F9", [36, 5, 0.4, 20]),
    ("F10", sum(22 * (1 + 0.04 / 12) ** (240 - k) for k in range(240)), "F10", [22, 0.04, 240]),
    ("F11", 430 / 720, "F11", [430, 720]), ("F12", max(0, 13000 - 10000), "F12", [13000, 10000]),
    ("F13", 101.0 / 85 - 1, "F13", [101.0, 85]), ("F14", 900 / 300, "F14", [900, 300]),
    ("F15", 0.14 * 50000, "F15", [0.14, 50000]),
]
JS = ("const E=require(require('path').join(process.env.AIPORT_ROOT,'site/assets/in-engine.js'));"
      "const q=JSON.parse(require('fs').readFileSync(0,'utf8'));"
      "console.log(JSON.stringify(q.map(([f,a])=>E[f](...a))))")
res = subprocess.run([os.environ.get("NODE", "node"), "-e", JS],
                     input=json.dumps([[c[2], c[3]] for c in CASES]),
                     capture_output=True, text=True, encoding="utf-8", check=True)
worst = 0.0
for (name, py, _, _), js in zip(CASES, json.loads(res.stdout)):
    worst = max(worst, abs(py - js))
    print(f"{name:4s} 파이썬 {py:>12,.4f}  사이트 {js:>12,.4f}")
print(f"가장 큰 차이 {worst:.2e}")
T = json.loads((Path(ROOT) / "site" / "data" / "in_tests.json").read_text(encoding="utf-8"))
print(f"공개 시험 결과: {T['n']}개 가운데 실패 {T['fail']}개 (실행 시각 {T['run'][:10]})")
assert worst < 1e-6 and T["fail"] == 0
