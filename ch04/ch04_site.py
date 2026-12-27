# G01·S05 화면 계산을 node 로 불러 파이썬 식과 맞춘다
import json, os, subprocess, sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root or not Path(root).is_dir():
    print("사이트 소스가 없으면 ch04/out/ 출력을 읽는다"); sys.exit(2)
JS = r"""
const path = require('path'), R = process.argv[1]; global.window = global;
for (const f of ['in-engine', 'in-model', 'in-common'])
  require(path.join(R, 'site/assets', f + '.js'));
const spec = {}; global.APUI = { mount: s => { spec[s.id] = s; } };
global.IN3 = { view: () => '' };
for (const s of ['G01', 'S05']) require(path.join(R, 'site/assets/screens', s + '.js'));
const c = { F: { money: APM.money, n: (x, d) => x.toFixed(d),
  pct: (x, d) => (x * 100).toFixed(d) + '%' }, charts: { table: () => '', line: () => '' },
  hbars: () => '', href: () => '', W: 420,
  D: { in_ledger: require(path.join(R, 'site/data/in_ledger.json')) } };
const h = APM.CC.ko.d, k = o => Object.fromEntries(o.k.map(x => [x[0], x[1]]));
const g = { who: 'me', spm: 0, spn: 240, spr: 2 }, s = { pen: 60, si: 150, n: '240', r: 2 };
console.log(JSON.stringify([
  ['G01 처음 값', k(spec.G01.calc({ ...h, ...g }, c))],
  ['G01 필요 5억', k(spec.G01.calc({ ...h, ...g, need_death: 50000 }, c))],
  ['G01 +연금 60', k(spec.G01.calc({ ...h, ...g, need_death: 50000, spm: 60 }, c))],
  ['S05 처음 값', k(spec.S05.calc({ ...h, ...s }, c))],
  ['S05 수익률 0%', k(spec.S05.calc({ ...h, ...s, r: 0 }, c))]]));
"""
res = subprocess.run([os.environ.get("NODE", "node"), "-e", JS, root],
                     capture_output=True, text=True, encoding="utf-8", check=True)
site = dict(json.loads(res.stdout))
for name, v in site.items():
    keys = [x for x in ("공백", "내 몫", "덮는 비율", "월 지출 몇 달치", "버티는 기간") if x in v]
    print(f"{name:<11}", " / ".join(f"{x} {v[x]}" for x in keys))

pv = 60 * (1 - (1 + 0.02 / 12) ** -240) / (0.02 / 12)
assert site["G01 +연금 60"]["공백"] == f"{(50000 - 11000 - pv) / 10000:.2f}억원"
print(f"파이썬 현재가치 {pv:,.1f} 로 G01 공백 일치")
tests = json.loads((Path(root) / "site/data/in_tests.json").read_text(encoding="utf-8"))
for t in tests["tests"]:
    if t["name"][0].startswith(("F1 ", "PV")):
        print(f"시험 {t['name'][0]}: 기대 {t['exp']} 결과 {t['got']}")
