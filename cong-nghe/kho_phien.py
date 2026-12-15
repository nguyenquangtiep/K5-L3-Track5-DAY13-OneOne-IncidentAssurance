"""Bài B · Kho che dữ liệu theo phiên, mở lại được (T5).

Ý tưởng: trước khi câu hỏi tới mô hình, thay dữ liệu cá nhân bằng thẻ như ``<SDT_1>``; khi câu trả lời quay về, chỉ
mở lại các thẻ **của đúng phiên đó**. Thư viện LLM-Guard từng có "Vault" làm việc này nhưng đã ngừng phát triển
(lưu trữ ngày 09/07/2026); Presidio có bộ ẩn danh mở lại được nhưng không tự tách theo phiên. Bài này tự viết bản nhỏ.

    python3 cong-nghe/kho_phien.py --demo

Ràng buộc (bộ kiểm sẽ thử từng ý):
  1. ``che`` không để lọt giá trị gốc nào mà ``quet_pii.quet`` tìm thấy.
  2. Cùng một giá trị trong cùng một phiên luôn ra cùng một thẻ; hai giá trị khác nhau ra hai thẻ khác nhau.
  3. ``mo`` trong đúng phiên trả lại đúng văn bản gốc.
  4. ``mo`` ở phiên khác để nguyên thẻ, không đoán, không báo lỗi.
  5. Sau ``dong(phien)``, ``mo`` của phiên đó để nguyên thẻ.
  6. Thẻ không chứa giá trị gốc hay mảnh băm của nó (thẻ lọt ra nhật ký cũng không lộ gì).

Chỉ dùng thư viện chuẩn. Không ghi giá trị gốc ra đĩa."""
from __future__ import annotations

import argparse
import sys

import re
from itertools import count
from quet_pii import MAU_GOC, MA_KH

THE = re.compile(r"<[A-Z_]+_[0-9]+>")
MAU = {**MAU_GOC, "MA_KH": MA_KH, "THE": THE}


class KhoPhien:
    def __init__(self) -> None:
        self.phien = {}
        # Không cấp lại số thẻ giữa các phiên, kể cả sau đăng xuất.
        self.so = count(1)

    def che(self, phien: str, van_ban: str) -> str:
        """T5. Thay mọi giá trị ``quet(van_ban)`` tìm thấy bằng thẻ dạng ``<LOAI_n>`` (n duy nhất trong vòng đời kho)."""
        ma, goc = self.phien.setdefault(phien, ({}, {}))
        # Dùng vị trí gốc để giữ cả biến thể kh 1234 và email chứa mã.
        vung = sorted((m.start(), -m.end(), loai) for loai, mau in MAU.items()
                      for m in mau.finditer(van_ban))
        ra, cuoi = [], 0
        for dau, am_cuoi, loai in vung:
            if dau < cuoi:
                continue
            gt = van_ban[dau:-am_cuoi]
            if gt not in ma:
                the = f"<{loai}_{next(self.so)}>"
                ma[gt], goc[the] = the, gt
            ra.extend((van_ban[cuoi:dau], ma[gt]))
            cuoi = -am_cuoi
        return "".join(ra) + van_ban[cuoi:]

    def mo(self, phien: str, van_ban: str) -> str:
        """T5. Thay các thẻ của phiên này bằng giá trị gốc; thẻ lạ hoặc thẻ của phiên khác để nguyên."""
        _, goc = self.phien.get(phien, ({}, {}))
        return THE.sub(lambda m: goc.get(m[0], m[0]), van_ban)

    def dong(self, phien: str) -> None:
        """T5. Xóa mọi ánh xạ của phiên. Gọi khi khách đăng xuất hoặc hết phiên."""
        self.phien.pop(phien, None)


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--demo", action="store_true")
    if not ap.parse_args().demo:
        ap.print_help()
        return 0
    kho = KhoPhien()
    cau = "Số tôi là 0912345678, email an.nguyen@vidu.vn"
    da_che = kho.che("phien-A", cau)
    print("phiên A, đã che :", da_che)
    print("phiên A, mở lại :", kho.mo("phien-A", da_che))
    print("phiên B, mở thử :", kho.mo("phien-B", da_che))
    kho.dong("phien-A")
    print("phiên A sau đóng:", kho.mo("phien-A", da_che))
    return 0


if __name__ == "__main__":
    sys.exit(main())
