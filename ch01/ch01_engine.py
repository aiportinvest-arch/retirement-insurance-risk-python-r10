# 사이트의 화면 계산(I06, V01)을 node 로 불러 파이썬 값과 맞춰 본다
import json, os, subprocess, sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root or not Path(root).is_dir():
    print("사이트 소스가 없으면 ch01/out/ 출력을 읽는다"); sys.exit(2)
JS = r"""
const path = require('path'), R = process.argv[1]; global.window = global;
for (const f of ['in-engine', 'in-model', 'in-common'])
  require(path.join(R, 'site/assets', f + '.js'));
const spec = {}; global.APUI = { mount: s => { spec[s.id] = s; } };
for (const s of ['I06', 'V01']) require(path.join(R, 'site/assets/screens', s + '.js'));
const c = { F: { money: APM.money, n: (x, d) => x.toFixed(d),
  pct: (x, d) => (x * 100).toFixed(d) + '%' }, charts: { table: () => '' }, hbars: () => '',
  D: { in_ledger: require(path.join(R, 'site/data/in_ledger.json')) } };
const h = APM.CC.ko.d;
const k = o => Object.fromEntries(o.k.map(x => [x[0], x[1]]));
console.log(JSON.stringify({
  I06: k(spec.I06.calc(h, c)),
  need: k(spec.I06.calc({ ...h, need_death: 50000 }, c)),
  V01: k(spec.V01.calc({ p: 0.2, amt: 10000, prem: 40 }, c)) }));
"""
out = subprocess.run([os.environ.get("NODE", "node"), "-e", JS, root],
                     capture_output=True, text=True, encoding="utf-8", check=True).stdout
site = json.loads(out)
for name, vals in site.items():
    print(f"[{name}]", " / ".join(f"{a} {b}" for a, b in vals.items()))

# 파이썬 쪽 손계산: 집 전손과 사망
got = min(15000, 30000 * 15000 / (0.8 * 30000))
mine, need = 30000 - got, 50000 - 11000
assert site["I06"]["가장 큰 내 몫"] == f"{mine / 10000:g}억원"
assert site["I06"]["월 지출 몇 달치"] == f"{mine / 380:.1f}"
assert site["need"]["가장 큰 내 몫"] == f"{need / 10000:g}억원"
assert site["V01"]["1원당 기대 지급"] == f"{0.002 * 10000 / 40:.2f}"
print("파이썬 손계산과 화면 계산: 일치")

data = Path(root) / "site" / "data"
led = json.loads((data / "in_ledger.json").read_text(encoding="utf-8"))["items"]
for i in ("kr_fire_80", "kr_med_lr_2025"):
    x = next(a for a in led if a["id"] == i)
    print(f"장부 {i}: {x['v']}{x['unit']} 상태 {x['st']}")
tests = json.loads((data / "in_tests.json").read_text(encoding="utf-8"))
print(f"엔진 시험 {tests['n']}건, 실패 {tests['fail']}건")
for t in tests["tests"]:
    if t["name"][0].split()[0] in ("F4", "F8", "F14"):
        print(f"  {t['name'][0]}  기대 {t['exp']}  결과 {t['got']}")
