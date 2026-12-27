# 사이트의 matrix 와 F6 를 node 로 불러 여러 가구에서 결과를 본다
import json, os, subprocess, sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root or not Path(root).is_dir():
    print("사이트 소스가 없으면 ch03/out/ 출력을 읽는다"); sys.exit(2)
JS = r"""
const path = require('path'), R = process.argv[1]; global.window = global;
for (const f of ['in-engine', 'in-model', 'in-common'])
  require(path.join(R, 'site/assets', f + '.js'));
const h = APM.CC.ko.d, out = { cases: [] };
for (const [name, patch] of JSON.parse(process.argv[2])) {
  const X = APC.matrix({ ...h, ...patch });
  out.cases.push([name, X.cols.length, X.gaps, X.dups, X.split, X.stack]);
}
out.f6 = [[3000, [10000, 10000]], [15000, [10000, 10000]], [3000, [10000, 30000]]]
  .map(([loss, l]) => [loss, l, APE.F6(loss, l)]);
console.log(JSON.stringify(out));
"""
cases = [("처음 값", {}), ("본인만", {"fam": "1"}), ("2인", {"fam": "2"}),
         ("4인", {"fam": "4"}), ("재건축가 0", {"homeV": 0}),
         ("차 한도 0", {"autoBI": 0, "autoPD": 0}), ("10번 줄 삭제", {"p10r": "none"}),
         ("1번 줄 삭제", {"p1r": "none"}), ("8번 줄 삭제", {"p8r": "none"})]
res = subprocess.run([os.environ.get("NODE", "node"), "-e", JS, root, json.dumps(cases)],
                     capture_output=True, text=True, encoding="utf-8", check=True)
s = json.loads(res.stdout)
print("가구                열  빈칸  겹침  실손  정액")
for name, cols, g, d, sp, st in s["cases"]:
    print(f"{name:<14}{cols:>5}{g:>6}{d:>6}{sp:>6}{st:>6}")
base = s["cases"][0]
assert base[2:] == [7, 2, 1, 1]
for loss, limits, r in s["f6"]:
    total = min(loss, sum(limits))
    mine = [total * x / sum(limits) for x in limits]
    assert all(abs(a - b) < 1e-9 for a, b in zip(mine, r["shares"]))
    print(f"F6 손해 {loss:,} 한도 {limits}: 지급 {r['paid']:,} 더 받음 {r['extra']:,}")
print("파이썬 분담식과 F6: 일치")
