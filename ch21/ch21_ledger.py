"""장부의 참고 값(C01·C03)을 읽고, 예시 가구의 채운 비율을 사이트 함수로 확인한다."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root or not (Path(root) / "site" / "data" / "in_ledger.json").is_file():
    print("사이트 소스가 없으면 ch21/out/ 출력을 읽는다")
    sys.exit(2)
assets = Path(root) / "site" / "assets"
ledger = Path(root) / "site" / "data" / "in_ledger.json"

items = {x["id"]: x for x in json.loads(ledger.read_text(encoding="utf-8"))["items"]}
for key in ("kr_oop_lo", "kr_oop_hi"):
    x = items[key]
    print(f"{key}: {x['v']}만원/년 ({x['st']}, {x['asof']}) = 월 소득 600의 {x['v'] / 600:.2f}달 치")
ids = ["kr_storm_take", "kr_med_cnt", "kr_life_prem", "us_life_own",
       "us_life_gap", "mx_adults", "mx_prem_gdp", "mx_prem_gdp_10y"]
print("C03 참고 표 항목:", len(ids))
for key in ids:
    x = items[key]
    print(f"  {key}: {x['v']} {x['unit']} | {x['st']} | {x['asof']}")

JS = """
const path = require("path"), dir = process.argv[1];
global.window = globalThis;
require(path.join(dir, "in-model.js"));
require(path.join(dir, "in-common.js"));
const out = {};
for (const fam of ["1", "2", "3", "4"]) {
  const X = APC.matrix(Object.assign({}, APM.profile(), {fam}));
  const all = X.rows.flatMap(r => X.cols.map(w => r.cells[w].st));
  out[fam] = [all.filter(s => s === "cov" || s === "dup").length,
              all.filter(s => s === "gap").length, all.filter(s => s === "na").length];
}
console.log(JSON.stringify(out));
"""
node = os.environ.get("NODE", "node")
res = subprocess.run([node, "-e", JS, str(assets)], capture_output=True, text=True,
                     encoding="utf-8", check=True)
print("가족 구성 | 채운 칸 | 빈칸 | 해당 적음 | 채운 비율")
for fam, (filled, gap, na) in json.loads(res.stdout).items():
    print(f"  {fam}명 | {filled:>2} | {gap:>2} | {na:>2} | {filled / (filled + gap):.1%}")
