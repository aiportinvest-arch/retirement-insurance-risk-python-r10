# I05 의 할 일 세기와 '조회 결과를 내 표에 맞추기'를 파이썬으로 다시 쓴 것(가상 입력).
TASKS = ["가입 내역 조회", "숨은 보험금 조회", "표와 맞춰 빠진 줄 적기", "가족 명의 계약 확인", "연락처 고치기"]


def count(done_flags):
    done = sum(done_flags)
    left = len(done_flags) - done
    first = next((i + 1 for i, d in enumerate(done_flags) if not d), None)
    return left, done, first


for done in (0, 1, 2, 3, 5):
    flags = [i < done for i in range(len(TASKS))]
    left, n, first = count(flags)
    print(f"한 일 {n}개: 남은 일 {left}/5 ({left / 5:.0%}), 다음 번호 {first}")

# 가상의 내 표(I01)와 가상의 조회 결과. (위험, 대상, 가입금액 만원)
mine = [("death", "me", 10000), ("med", "me", 5000), ("med", "sp", 5000), ("liab", "hh", 10000)]
found = [("death", "me", 10000), ("med", "me", 5000), ("med", "sp", 5000),
         ("liab", "hh", 10000), ("liab", "hh", 10000), ("ci", "sp", 2000)]


def missing(mine_rows, found_rows):
    rest = list(mine_rows)
    out = []
    for row in found_rows:
        if row in rest:
            rest.remove(row)          # 같은 줄은 한 번만 짝짓는다
        else:
            out.append(row)
    return out


rows = missing(mine, found)
print("표에 빠진 줄:", len(rows))
for risk, who, amt in rows:
    print(f"  위험={risk} 대상={who} 가입금액={amt:,}만원")
after = mine + rows
keys = [(r, w) for r, w, _ in after]
print("더한 뒤 줄 수:", len(after))
print("같은 (위험, 대상)이 두 번 이상:", sorted({k for k in keys if keys.count(k) > 1}))
