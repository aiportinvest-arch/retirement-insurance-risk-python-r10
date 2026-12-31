"""장부의 보호 한도를 읽고, node로 부른 F12와 파이썬 값을 맞춘다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root or not (Path(root) / "site" / "data" / "in_ledger.json").is_file():
    print("사이트 소스가 없으면 ch20/out/ 출력을 읽는다")
    sys.exit(2)
engine = Path(root) / "site" / "assets" / "in-engine.js"
ledger = Path(root) / "site" / "data" / "in_ledger.json"

items = {x["id"]: x for x in json.loads(ledger.read_text(encoding="utf-8"))["items"]}
for key in ("kr_dep_lim", "us_guaranty"):
    x = items[key]
    value = "값 없음" if x["v"] is None else f"{x['v']:,}{x['unit']}"
    print(f"{key}: {value}")
    print(f"  상태 {x['st']} / 기준 {x['asof'] or '—'}")
    print(f"  메모 {x['note'][0]}")
print("mx_ 보호 한도 항목:",
      [k for k in items if k.startswith("mx_") and ("lim" in k or "guar" in k)])

limit = items["kr_dep_lim"]["v"]
amounts = [13000, 4000, 0]                       # 화면 예시(가상)
JS = """
const E = require(process.argv[1]), [a, lim] = JSON.parse(process.argv[2]);
const outs = a.map(x => E.F12(x, lim));
console.log(JSON.stringify([outs, E.sum(outs), E.sum([null, 5, NaN])]));
"""
node = os.environ.get("NODE", "node")
res = subprocess.run([node, "-e", JS, str(engine), json.dumps([amounts, limit])],
                     capture_output=True, text=True, encoding="utf-8", check=True)
outs, total, probe = json.loads(res.stdout)

mine = [max(0, a - limit) for a in amounts]
assert outs == mine and total == sum(mine)
print("회사별 보호 밖(node):", outs, "/ 합:", total)
print("회사별 보호 밖(파이썬):", mine, "/ 합:", sum(mine))
print("E.sum([null, 5, NaN]) =", probe)
