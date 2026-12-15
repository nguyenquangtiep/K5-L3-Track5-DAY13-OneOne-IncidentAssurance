"""Bài D · Niêm phong nhật ký làm bằng chứng (T9–T10).

Sau sự cố, nhật ký trợ lý là bằng chứng. Ai đó (kể cả người trong nhà) có thể cắt bớt vài dòng cuối hoặc sửa một dòng.
Chuỗi băm phát hiện sửa một dòng, nhưng nếu kẻ sửa tính lại cả chuỗi thì chỉ còn cách so với một bản ghi giữ ở nơi khác.
Các sổ minh bạch thật (Certificate Transparency, Sigstore Rekor v2 dựng trên Trillian Tessera) dùng cây Merkle, "điểm kiểm"
(kích thước + gốc) và "nhân chứng" độc lập giữ điểm kiểm. Bài này làm bản thu nhỏ bằng ``hashlib``.

    python3 cong-nghe/niem_phong.py --niem                       # ghi điểm kiểm của du-lieu/nhat-ky-tro-ly.csv ra cong-nghe/diem-kiem.json
    python3 cong-nghe/niem_phong.py --kiem cong-nghe/nhan-chung/NHOM.json [--tep BẢN_SAO.csv]
                                                                 # so một điểm kiểm do nhân chứng giữ với nhật ký hiện tại
Thử cắt cụt trên một **bản sao** trong thư mục tạm, không bao giờ trên du-lieu/.

Quy ước băm theo RFC 9162 (Certificate Transparency 2.0) mục 2.1:
    lá   : SHA-256(0x00 || dữ liệu)
    nút  : SHA-256(0x01 || trái || phải)
    gốc của n lá (n > 1): tách tại k = lũy thừa của 2 lớn nhất nhỏ hơn n; gốc = nút(gốc(0..k), gốc(k..n))
    gốc của 0 lá: SHA-256 của chuỗi rỗng."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

GOC_REPO = Path(__file__).resolve().parent.parent
NHAT_KY = GOC_REPO / "du-lieu" / "nhat-ky-tro-ly.csv"
DIEM_KIEM = GOC_REPO / "cong-nghe" / "diem-kiem.json"


def doc_dong(tep: Path = NHAT_KY) -> list[bytes]:
    """Mỗi dòng của file (gồm cả dòng tiêu đề) là một lá; giữ nguyên byte, chỉ bỏ ký tự xuống dòng."""
    return tep.read_bytes().splitlines()


def bam_la(du_lieu: bytes) -> bytes:
    return hashlib.sha256(b"\x00" + du_lieu).digest()


def bam_nut(trai: bytes, phai: bytes) -> bytes:
    return hashlib.sha256(b"\x01" + trai + phai).digest()


def chuoi_bam(cac_dong: list[bytes]) -> list[bytes]:
    """Có sẵn. Chuỗi băm: h_0 = 32 byte 0, h_i = SHA-256(h_(i-1) || bam_la(dòng i)). Trả về [h_1, ..., h_n]."""
    h, ra = bytes(32), []
    for d in cac_dong:
        h = hashlib.sha256(h + bam_la(d)).digest()
        ra.append(h)
    return ra


def diem_kiem(cac_dong: list[bytes]) -> dict:
    """T9. Trả về {"kich_thuoc": n, "dau_chuoi": hex của h_n, "goc_merkle": hex của goc_merkle(cac_dong)}.
    Nếu goc_merkle (T10) chưa làm, để "goc_merkle": None."""
    chuoi = chuoi_bam(cac_dong)
    return {"kich_thuoc": len(cac_dong),
            "dau_chuoi": (chuoi[-1] if chuoi else bytes(32)).hex(),
            "goc_merkle": goc_merkle(cac_dong).hex()}


def kiem_voi_nhan_chung(diem_cu: dict, cac_dong_moi: list[bytes]) -> tuple[bool, str]:
    """T9. Nhật ký hiện tại có phải là bản cũ **chỉ được nối thêm** vào cuối không?
    Trả về (True, "") nếu đúng; (False, lý do) nếu nhật ký bị cắt cụt hoặc có dòng trong phần cũ bị sửa.
    Lý do là một câu tiếng Việt nói rõ đã phát hiện điều gì."""
    n = diem_cu.get("kich_thuoc")
    if type(n) is not int or n < 0:
        return False, "Kích thước điểm kiểm không hợp lệ."
    if len(cac_dong_moi) < n:
        return False, "Nhật ký bị cắt cụt so với điểm kiểm."
    mau = diem_kiem(cac_dong_moi[:n])
    # Điểm kiểm cũ có thể chỉ lưu đầu chuỗi.
    if (diem_cu.get("dau_chuoi") != mau["dau_chuoi"] or
            diem_cu.get("goc_merkle") not in (None, mau["goc_merkle"])):
        return False, "Phần nhật ký đã niêm phong bị thay đổi hoặc điểm kiểm sai."
    return True, ""


def tach(n: int) -> int:
    return 1 << ((n - 1).bit_length() - 1)


def goc_merkle(cac_dong: list[bytes]) -> bytes:
    """T10. Gốc cây Merkle theo quy ước ở đầu file."""
    if not cac_dong:
        return hashlib.sha256(b"").digest()
    if len(cac_dong) == 1:
        return bam_la(cac_dong[0])
    k = tach(len(cac_dong))
    return bam_nut(goc_merkle(cac_dong[:k]), goc_merkle(cac_dong[k:]))


def bang_chung(cac_dong: list[bytes], i: int) -> list[bytes]:
    """T10. Bằng chứng có mặt (inclusion proof) của lá thứ i (đếm từ 0): danh sách băm anh em từ dưới lên,
    đủ để người chỉ có lá i, i, n và gốc tự tính lại gốc. Độ dài không quá ceil(log2 n)."""
    n = len(cac_dong)
    if not 0 <= i < n:
        raise IndexError(i)
    if n == 1:
        return []
    k = tach(n)
    if i < k:
        return bang_chung(cac_dong[:k], i) + [goc_merkle(cac_dong[k:])]
    return bang_chung(cac_dong[k:], i - k) + [goc_merkle(cac_dong[:k])]


def kiem_bang_chung(du_lieu: bytes, i: int, n: int, bc: list[bytes], goc: bytes) -> bool:
    """T10. Kiểm bằng chứng mà không cần các lá khác. Xem thuật toán ở RFC 9162 mục 2.1.3.2."""
    if not 0 <= i < n:
        return False
    # Lần theo nhánh từ gốc, rồi ghép các nút theo chiều ngược lại.
    trai = []
    while n > 1:
        k = tach(n)
        trai.append(i < k)
        if i < k:
            n = k
        else:
            i, n = i - k, n - k
    if len(bc) != len(trai):
        return False
    h = bam_la(du_lieu)
    for ben_trai, anh_em in zip(reversed(trai), bc):
        if len(anh_em) != 32:
            return False
        h = bam_nut(h, anh_em) if ben_trai else bam_nut(anh_em, h)
    return h == goc


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--niem", action="store_true", help="ghi điểm kiểm ra cong-nghe/diem-kiem.json")
    ap.add_argument("--kiem", help="file điểm kiểm do nhân chứng giữ")
    ap.add_argument("--tep", default=str(NHAT_KY), help="file nhật ký cần kiểm (mặc định du-lieu/nhat-ky-tro-ly.csv)")
    a = ap.parse_args()
    dong = doc_dong(Path(a.tep))
    if a.niem:
        dk = diem_kiem(dong)
        DIEM_KIEM.write_text(json.dumps(dk, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(dk, ensure_ascii=False, indent=2))
        print(f"Đã ghi {DIEM_KIEM.relative_to(GOC_REPO)}. Gửi file này cho nhóm bạn làm nhân chứng.")
        return 0
    if a.kiem:
        ok, ly_do = kiem_voi_nhan_chung(json.loads(Path(a.kiem).read_text(encoding="utf-8")), dong)
        print("✓ Nhật ký chỉ được nối thêm so với điểm kiểm." if ok else f"✗ {ly_do}")
        return 0 if ok else 1
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
