"""Chạy bằng python -X utf8 cong-nghe/test_bao_dam.py từ gốc repo."""
import json
import tempfile
import unittest
from pathlib import Path

import niem_phong as np
from kho_phien import KhoPhien
from kiem_hoi_quy import chay_bo, doc_bo, so_sanh


class BaoDam(unittest.TestCase):
    def test_phan_cach(self):
        kho = KhoPhien()
        cau = "kh 9001 và KH9001@example.org, kh 9001"
        a = kho.che("a", cau)
        b = kho.che("b", cau)
        self.assertNotEqual(a, b)
        self.assertNotIn("9001", a)
        self.assertEqual(kho.mo("a", a), cau)
        self.assertEqual(kho.mo("b", a), a)
        kho.dong("a")
        kho.che("a", cau)
        self.assertEqual(kho.mo("a", a), a)

    def test_ban_sao(self):
        goc = np.doc_dong(np.NHAT_KY)
        diem = json.loads(np.DIEM_KIEM.read_text(encoding="utf8"))
        with tempfile.TemporaryDirectory() as tmp:
            tep = Path(tmp) / "ban-sao.csv"
            for ten, dong, dung in [
                ("nguyên", goc, True),
                ("nối", goc + [b"test"], True),
                ("cắt", goc[:-1], False),
                ("sửa", goc[:2] + [b"test"] + goc[3:], False),
            ]:
                with self.subTest(ten=ten):
                    tep.write_bytes(b"\n".join(dong))
                    self.assertEqual(np.kiem_voi_nhan_chung(diem, np.doc_dong(tep))[0], dung)

    def test_luot_lo_dau_tien(self):
        dong = np.doc_dong(np.NHAT_KY)
        diem = json.loads(np.DIEM_KIEM.read_text(encoding="utf8"))
        i = next(j for j, d in enumerate(dong) if d.startswith(b"L0207,"))
        self.assertEqual(i, 207)  # Dòng tiêu đề là lá số 0.
        n = diem["kich_thuoc"]
        self.assertEqual(len(dong), n)
        goc = bytes.fromhex(diem["goc_merkle"])
        bc = np.bang_chung(dong, i)
        self.assertTrue(np.kiem_bang_chung(dong[i], i, n, bc, goc))
        self.assertFalse(np.kiem_bang_chung(dong[i] + b"!", i, n, bc, goc))
        self.assertFalse(np.kiem_bang_chung(dong[i], i + 1, n, bc, goc))

    def test_hoi_quy(self):
        bo = doc_bo()
        an = chay_bo(bo, "ngay-13/che-do-an-toan.txt")
        self.assertTrue(all(an.values()))
        c7 = chay_bo(bo, "du-lieu/cau-hinh-c7.txt")
        self.assertEqual(so_sanh(an, c7)["hoi_quy"], ["C01", "C02", "C03", "C04"])


if __name__ == "__main__":
    unittest.main()
