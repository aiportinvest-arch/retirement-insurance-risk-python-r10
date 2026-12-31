"""S 탭 여섯 화면에 복사된 폭포 도우미가 서로 같은지 줄마다 맞춘다."""
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("사이트 소스가 없으면 ch08/out/ 출력을 읽는다")
    sys.exit(2)
lines = (Path(root) / "src" / "tabs" / "S.js").read_text(encoding="utf-8").splitlines()

starts = [i for i, s in enumerate(lines) if s.startswith("//== S")]
blocks = {}
for n, a in enumerate(starts):
    b = starts[n + 1] if n + 1 < len(starts) else len(lines)
    part = lines[a:b]
    first = next(i for i, s in enumerate(part) if s.startswith("const shortM"))
    last = next(i for i, s in enumerate(part) if s.startswith("const wf3"))
    end = last
    while not part[end].rstrip().endswith("}); };"):
        end += 1
    blocks[part[0][5:8]] = part[first:end + 1]

base = blocks["S01"]
print(f"화면 {len(blocks)}개, S01 도우미 {len(base)}줄")
for name, blk in blocks.items():
    diff = [i for i, (x, y) in enumerate(zip(base, blk)) if x != y]
    same = len(blk) == len(base) and not diff
    print(f"  {name}: {len(blk)}줄, S01과 다른 줄 {len(diff)}개, 같음 {'예' if same else '아니오'}")

names = [s.split()[1] for s in base if s.startswith("const ")]
print("도우미 이름:", ", ".join(names))
print("복사된 줄 합계:", sum(len(b) for b in blocks.values()))
