# G02·S06 화면 계산을 node 로 불러 파이썬 식과 맞춘다
import json, os, subprocess, sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root or not Path(root).is_dir():
    print("사이트 소스가 없으면 ch05/out/ 출력을 읽는다"); sys.exit(2)
JS = r"""
const path = require('path'), R = process.argv[1]; global.window = global;
for (const f of ['in-engine', 'in-model', 'in-common'])
  require(path.join(R, 'site/assets', f + '.js'));
const spec = {}; global.APUI = { mount: s => { spec[s.id] = s; } };
global.IN3 = { view: () => '' };
for (const s of ['G02', 'S06']) require(path.join(R, 'site/assets/screens', s + '.js'));
const c = { F: { money: APM.money, n: (x, d) => x.toFixed(d),
  pct: (x, d) => (x * 100).toFixed(d) + '%' }, charts: { table: () => '', line: () => '' },
  href: () => '', W: 420,
  D: { in_ledger: require(path.join(R, 'site/data/in_ledger.json')) } };
const h = APM.CC.ko.d, k = o => Object.fromEntries(o.k.map(x => [x[0], x[1]]));
const g = { who: 'me', treat: 0, repl: 0 };
const s = { lm: 6, lp: 70, tr: 50, pd: 0, cause: 'off', wc: 300, gr: 0 };
const G = p => k(spec.G02.calc({ ...h, ...g, ...p }, c));
const S = p => k(spec.S06.calc({ ...h, ...s, ...p }, c));
console.log(JSON.stringify([
  ['G02 본인', G({})], ['G02 배우자', G({ who: 'sp' })],
  ['G02 대체 200', G({ who: 'sp', repl: 200 })], ['G02 가족 1인', G({ who: 'sp', fam: '1' })],
  ['S06 처음 값', S({})], ['S06 공적·단체', S({ pd: 100, gr: 150 })],
  ['S06 업무상', S({ pd: 100, gr: 150, cause: 'work' })],
  ['S06 6번 줄 본인', S({ p6t: 'me' })]]));
"""
res = subprocess.run([os.environ.get("NODE", "node"), "-e", JS, root],
                     capture_output=True, text=True, encoding="utf-8", check=True)
site = dict(json.loads(res.stdout))
for name, v in site.items():
    items = [x for x in v.items() if x[0] in ("일시금으로 버티는 개월", "비상자금 더한 개월",
             "장해 일시금", "내 몫", "월 지출 몇 달치", "막은 몫")]
    print(f"[{name}]", " / ".join(f"{a} {b}" for a, b in items))

assert site["G02 배우자"]["일시금으로 버티는 개월"] == f"{3000 / 380:.1f}"
assert site["G02 대체 200"]["비상자금 더한 개월"] == f"{4500 / (380 - 200):.1f}"
loss = 600 * 0.7 * 6 + 50 * 6
assert site["S06 공적·단체"]["내 몫"] == f"{loss - 100 * 6 - 150 * 6:,.0f}만원"
print("파이썬 식과 화면 계산: 일치")
