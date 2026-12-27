# 내 보험, 낸 만큼 막아 주는가 — 파이썬 코드판 (퇴직연금 10권)의 코드

지은이 Jason Lee. 책에 실린 스크립트와 실행 결과를 장별로 모은 저장소입니다.

## 구성

| 폴더 | 장 | 스크립트 |
|---|---|---|
| `ch01/` | 1장 보험은 무엇을 사는가 | ch01_engine.py, ch01_summary.py |
| `ch02/` | 2장 내 보험을 한 장에 적으면 무엇이 보이나 | ch02_premium.py, ch02_site.py |
| `ch03/` | 3장 빈칸과 겹친 칸은 어떻게 찾나 | ch03_matrix.py, ch03_site.py |
| `ch04/` | 4장 주 소득자가 떠나면 얼마가 비는가 | ch04_gap.py, ch04_site.py |
| `ch05/` | 5장 일을 못 하면 일시금은 몇 달 버티나 | ch05_months.py, ch05_site.py |
| `ch06/` | 6장 진단금은 치료 기간을 덮는가 | ch06_benefit.py, ch06_node.py |
| `ch07/` | 7장 간병 일당은 하루 간병비의 몇 %인가 | ch07_node.py, ch07_share.py |
| `ch08/` | 8장 입원 한 번에 누가 얼마를 내나 | ch08_fall.py, ch08_helpers.py, ch08_node.py |
| `ch09/` | 9장 실손은 세대마다 무엇이 다른가 | ch09_gen.py, ch09_own.py |
| `ch10/` | 10장 손해율이 오르면 내 보험료는 어떻게 되나 | ch10_ledger.py, ch10_rate.py |
| `ch11/` | 11장 의무보험 한도는 어디까지 막나 | ch11_ledger.py, ch11_limits.py |
| `ch12/` | 12장 상대가 무보험이면 누가 내나 | ch12_uninsured.py, ch12_waterfall.py |
| `ch13/` | 13장 집을 덜 들면 얼마를 덜 받나 | ch13_engine.py, ch13_underinsured.py |
| `ch14/` | 14장 홍수·지진은 누가 막나 | ch14_disaster.py, ch14_support.py |
| `ch15/` | 15장 배상책임은 왜 겹쳐도 더 받지 못하나 | ch15_engine.py, ch15_split.py |
| `ch16/` | 16장 작은 위험은 스스로 감당할 수 있나 | ch16_grid.py, ch16_node.py |
| `ch17/` | 17장 자기부담금은 어떻게 고르나 | ch17_breakeven.py, ch17_node.py |
| `ch18/` | 18장 정기와 종신은 무엇을 비교해야 하나 | ch18_f10.py, ch18_node.py |
| `ch19/` | 19장 해약은 언제 손해인가 | ch19_node.py, ch19_surrender.py |
| `ch20/` | 20장 보험사가 망하면 무엇이 남나 | ch20_ledger.py, ch20_protect.py |
| `ch21/` | 21장 공적 보장의 바닥은 나라마다 어디인가 | ch21_floor.py, ch21_ledger.py |
| `ch22/` | 22장 두 나라에 걸친 가구는 무엇을 확인하나 | ch22_screen.py, ch22_sum2.py |
| `ch23/` | 23장 잊은 보험금은 어디에 있나 | ch23_ledger.py, ch23_tasks.py |
| `ch24/` | 24장 청구와 분쟁은 무엇으로 갈리나 | ch24_claim.py, ch24_screen.py |
| `ch25/` | 25장 가입 직후의 사고는 어떻게 되나 | ch25_ratio.py, ch25_screen.py |
| `ch26/` | 26장 한 장으로 다시 보는 우리 집 위험 | ch26_check.py, ch26_engine.py |

각 장 폴더의 `out/` 에 저자의 환경에서 실제로 돌려 얻은 출력이 있습니다.

## 실행

환경: Python 3.10 이상(저자 환경 3.13). 표준 라이브러리만 씁니다. 일부 스크립트는 Node.js 가 필요합니다.

```
python -B ch01/<스크립트 이름>.py
```

- 일부 스크립트는 다른 자료 없이 돕니다. 숫자는 스크립트가 만드는 가상 입력입니다.
- 나머지는 환경변수 `AIPORT_ROOT`(보험·위험관리 사이트 소스가 있는 폴더)를 지정해야 돕니다. 이 저장소에는 사이트 소스와 자료가 들어 있지 않습니다. 변수가 없으면 안내를 찍고 끝나니 `out/` 의 출력을 읽으십시오.
- 교육용 계산이며 보험 상품이나 가입·해지를 권하지 않습니다.

## 라이선스

MIT (LICENSE)
