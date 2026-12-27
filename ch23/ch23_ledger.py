# 출처 장부의 숨은 보험금 항목과 조회 경로를 읽어 합계를 맞춰 본다(주소는 개수만 센다).
import json
import os
import sys
from pathlib import Path

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT or not (Path(ROOT) / "site" / "data").is_dir():
    print("사이트 소스가 없으면 ch23/out/ 출력을 읽는다")
    sys.exit(2)

L = json.loads((Path(ROOT) / "site" / "data" / "in_ledger.json").read_text(encoding="utf-8"))
item = {x["id"]: x for x in L["items"]}

parts = ["kr_hidden_mid", "kr_hidden_mat", "kr_hidden_dorm"]
total = sum(item[i]["v"] for i in parts)
for i in parts:
    x = item[i]
    print(f"{x['t'][0]}: {x['v']}조 원, {x['st']}, {x['asof']}, 비중 {x['v'] / total:.1%}")
t = item["kr_hidden"]
print(f"세 항목의 합 {total:.4f}조 원 / 장부 합계 {t['v']}조 원 ({t['asof']})")
assert abs(total - t["v"]) < 0.05

paid = item["kr_hidden_paid"]
print(f"{paid['t'][0]}: {paid['v']}조 원, 기준 {paid['asof']}")
print("합계(한 시점의 잔액)와 환급(한 해의 흐름)은 나눠서 비율을 만들지 않는다")

print("조회 경로:")
for cty in ("KR", "US", "MX"):
    ps = [p for p in L["paths"] if p["cty"] == cty]
    print(f"  {cty}: {len(ps)}개")
    for p in ps:
        print(f"    - {p['t'][0]} [{p['st']}] 주소 {len(p['url'])}개")
