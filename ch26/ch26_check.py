# 장부 점검 규칙(build_data 의 check)과 E01·E04 의 세기를 파이썬으로 다시 쓴다.
import json
import os
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT or not (Path(ROOT) / "site" / "data").is_dir():
    print("사이트 소스가 없으면 ch26/out/ 출력을 읽는다")
    sys.exit(2)

L = json.loads((Path(ROOT) / "site" / "data" / "in_ledger.json").read_text(encoding="utf-8"))
items = L["items"]
STATES = {"원문", "2차", "확인 전"}


def problems(rows):
    bad, seen = [], set()
    for x in rows:
        if x["id"] in seen:
            bad.append("id 겹침")
        seen.add(x["id"])
        if not (len(x["t"]) == 3 and all(x["t"])):
            bad.append("이름 3언어")
        if x["st"] not in STATES:
            bad.append("상태")
        if not (x["v"] is None or isinstance(x["v"], (int, float))):
            bad.append("값")
    return bad


def year_of(s):
    found = re.findall(r"\d{4}", str(s or ""))
    return max(map(int, found)) if found else None


print("장부 점검 문제:", problems(items) or "없음")
broken = [dict(items[0]), dict(items[0], v="")]
print("일부러 망가뜨린 두 줄:", problems(broken))
cnt = Counter(x["st"] for x in items)
print(f"항목 {len(items)}, 원문 {cnt['원문']}, 2차 {cnt['2차']}, 확인 전 {cnt['확인 전']},"
      f" 값 있음 {sum(x['v'] is not None for x in items)}")
unv = [x for x in items if x["st"] == "확인 전"]
print("확인 전 가운데 값이 있는 항목:", [(x["id"], x["v"]) for x in unv if x["v"] is not None])
today = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()
age = (today - date.fromisoformat(L["reviewed"])).days
print(f"검토일 {L['reviewed']}, 오늘 {today}, 지난 날 {age}, 62일 기준 {'안' if age <= 62 else '밖'}")
old = [x for x in items if year_of(x.get("asof")) and today.year - year_of(x.get("asof")) >= 2]
print("기준 연도 2년 넘음:", len(old), "/ 기준일 없음:", sum(not x.get("asof") for x in items))
years = Counter(year_of(x.get("asof")) or 0 for x in items)
print("기준 연도별:", ", ".join(f"{y or '없음'}:{n}" for y, n in sorted(years.items())))
