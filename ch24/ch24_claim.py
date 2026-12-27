# K01 의 남은 개월과 K02 의 차이·제시율을 파이썬으로 다시 쓴 것(가상 입력).


def rem_months(years, elapsed):
    return years * 12 - elapsed


def gap(claimed, offered):
    return max(0, claimed - offered)


def offer_rate(claimed, offered):
    return offered / claimed if claimed > 0 else None


print("약관 기한(년), 지난 개월 -> 남은 개월")
for years, el in ((3, 0), (3, 10), (3, 36), (3, 40), (2, 24), (0, 10)):
    if years == 0:
        print(f"  기한 0(모름), 지난 {el}: 계산 안 함(확인 전)")
        continue
    r = rem_months(years, el)
    note = f"{r}개월 남음" if r >= 0 else f"{-r}개월 넘김"
    flag = " [화면에서 빨간 글자]" if r <= 6 else ""
    print(f"  {years}년, {el}개월: {note}{flag}")

print("청구, 제시(만원) -> 차이, 제시율")
for cl, of in ((1000, 700), (1000, 1000), (1000, 1200), (3000, 0), (0, 500)):
    r = offer_rate(cl, of)
    print(f"  {cl:>5,}, {of:>5,}: 차이 {gap(cl, of):>5,}, 제시율", "-" if r is None else f"{r:.1%}")

# 가상의 산정 내역: 항목별 청구액과 제시액, 빠진 이유
rows = [("입원비", 400, 400, ""), ("수술비", 450, 300, "지급 기준"), ("비급여 검사", 150, 0, "면책")]
print("항목별 차이(가상)")
for name, cl, of, why in rows:
    print(f"  {name}: 청구 {cl}, 제시 {of}, 차이 {gap(cl, of)} {why}")
total = sum(gap(c, o) for _, c, o, _ in rows)
print("차이 합:", total, "/ 전체 차이:", gap(sum(r[1] for r in rows), sum(r[2] for r in rows)))
