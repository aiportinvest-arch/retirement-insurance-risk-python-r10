"""15장 (b): 사이트 엔진 F6 의 네 결과를 파이썬 식과 맞춘다."""
import json
import os
import random
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root or not Path(root).is_dir():
    print("사이트 소스가 없으면 ch15/out/ 출력을 읽는다")
    sys.exit(2)
ENGINE = Path(root) / "site" / "assets" / "in-engine.js"
NODE = os.environ.get("NODE", "node")

random.seed(7)
cases = [(random.randrange(0, 40000, 500),
          [random.choice([0, 3000, 5000, 10000, 20000]) for _ in range(random.randint(0, 4))])
         for _ in range(500)]
cases += [(3000, [10000, 10000]), (15000, [10000, 10000]), (25000, [10000, 10000])]
JS = (
    "const E=require(process.argv[1]);"
    "const c=JSON.parse(require('fs').readFileSync(0,'utf8'));"
    "console.log(JSON.stringify(c.map(([l,a])=>E.F6(l,a))))"
)
out = subprocess.run([NODE, "-e", JS, str(ENGINE)], input=json.dumps(cases),
                     capture_output=True, text=True, encoding="utf-8", check=True).stdout
res = json.loads(out)

bad = 0
for (loss, lims), r in zip(cases, res):
    known = [x for x in lims if x > 0]  # 한도 0(모름)은 뺀다
    paid = min(loss, sum(known)) if known else 0
    alone = min(loss, max(known)) if known else 0
    ok = (abs(r["paid"] - paid) < 1e-6 and r["alone"] == alone
          and abs(r["extra"] - (paid - alone)) < 1e-6
          and abs(sum(r["shares"]) - paid) < 1e-6
          and len(r["shares"]) == len(known) and paid <= loss)
    bad += not ok
print("무작위·예시 %d건, 불일치 %d건" % (len(cases), bad))
print()
print("%7s %7s %7s %7s %s" % ("손해", "paid", "alone", "extra", "shares"))
for (loss, lims), r in list(zip(cases, res))[-3:]:
    print("%7d %7.0f %7.0f %7.0f %s" % (loss, r["paid"], r["alone"], r["extra"], [round(x) for x in r["shares"]]))
