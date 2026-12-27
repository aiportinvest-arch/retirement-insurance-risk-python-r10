# K03 의 날짜 바꾸기와 지급 비율을 파이썬으로 다시 쓰고, 계약 갈아타기의 빈 날을 센다(가상 값).
from datetime import date, timedelta


def ymd(n):
    """20260815 -> date, 없는 날짜나 범위 밖이면 None"""
    y, m, d = n // 10000, n // 100 % 100, n % 100
    if not 1900 <= y <= 2100:
        return None
    try:
        return date(y, m, d)
    except ValueError:
        return None


def pay_ratio(el, wp, rp, rr):
    if el < 0:
        return None
    if el <= wp:
        return 0.0
    return rr / 100 if el <= rp else 1.0


start = ymd(20260101)
for d1 in (20251231, 20260101, 20260401, 20260402, 20260815, 20270101, 20270102):
    el = (ymd(d1) - start).days
    r = pay_ratio(el, 90, 365, 50)
    print(f"진단 {d1}: 지난 {el:>4}일, 비율", "-" if r is None else f"{r:.0%}",
          "" if r is None else f"-> {3000 * r:,.0f}만원")
print("없는 날짜 20260230:", ymd(20260230), "/ 범위 밖 18991231:", ymd(18991231))
print("감액 끝을 면책보다 짧게 넣은 경우(면책 90, 끝 30): 끝 =", max(30, 90))

# 갈아타기(가상): 옛 계약이 끝나는 날과 새 계약의 시작일. 새 계약 면책 90일, 감액 끝 365일, 50%
old_end, new_start = date(2026, 6, 30), date(2026, 7, 1)
wait_end = new_start + timedelta(days=90)
full_from = new_start + timedelta(days=366)
print("새 계약 지급이 0%인 마지막 날:", wait_end)
print("새 계약 전액이 시작되는 날:", full_from)
print("옛 계약이 끝난 뒤 0% 구간:", (wait_end - old_end).days, "일")
print("옛 계약이 끝난 뒤 전액이 아닌 날:", (full_from - old_end).days - 1, "일")
for keep in (date(2026, 8, 31), date(2026, 9, 29)):
    print(f"옛 계약을 {keep}까지 두면 0% 구간:", max(0, (wait_end - keep).days), "일")
