# import_csv.py  (run with: python manage.py shell < res_proj/import_csv.py)
import csv
from res_proj.models import NhanVien, KhachHang, SanPham, KhuyenMai, HoaDon, ChiTietHoaDon
from decimal import Decimal

def load(path): return csv.DictReader(open(path, encoding="utf-8-sig"))

for r in load("nhan_vien.csv"):
    NhanVien.objects.get_or_create(Ma_nv=r["Ma_nv"], defaults={"Ten_nv":r["Ten_nv"],"Email":r["Email"],"Sdt":r["Sdt"]})

for r in load("khach_hang.csv"):
    KhachHang.objects.get_or_create(Ma_kh=r["Ma_kh"], defaults={"Ten_kh":r["Ten_kh"],"Email":r["Email"],"Sdt":r["Sdt"]})

for r in load("san_pham.csv"):
    SanPham.objects.get_or_create(Ma_sp=r["Ma_sp"], defaults={"Ten_sp":r["Ten_sp"],"Don_gia":Decimal(r["Don_gia"])})

for r in load("hoa_don.csv"):
    nv = NhanVien.objects.get(Ma_nv=r["Ma_nv"])
    HoaDon.objects.get_or_create(Ma_hd=r["Ma_hd"], defaults={"Ma_nv":nv,"Ngay_hd":r["Ngay_hd"],"Tong_tien":Decimal(r["Tong_tien"])})

for r in load("chi_tiet_hoa_don.csv"):
    hd = HoaDon.objects.get(Ma_hd=r["Ma_hd"])
    ChiTietHoaDon.objects.get_or_create(id=r["id"], defaults={"Ma_hd":hd,"Ma_sp":r["Ma_sp"],"So_luong":int(r["So_luong"]),"Don_gia":Decimal(r["Don_gia"])})