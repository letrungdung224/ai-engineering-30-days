#!/usr/bin/env python3
from pathlib import Path
root=Path(__file__).resolve().parents[1]
phases=sorted((root/"phases").glob("*"))
lessons=sorted((root/"phases").glob("*/bai-*.md"))
print(f"Giai doan: {len(phases)}")
print(f"Bai hoc: {len(lessons)}")
assert len(phases)==20
assert len(lessons)==523
for name in ["README.md","LICENSE","ROADMAP-30-NGAY.md","docs/DANH-MUC-523-BAI.md","docs/HUONG-DAN-UP-GITHUB.md"]:
    assert (root/name).exists(), name
print("OK: kho du 20 giai doan, 523 bai, file chinh day du.")
