from django.contrib import admin
from .models import NhanVien, HoaDon, ChiTietHoaDon, KhachHang, SanPham, KhuyenMai

# Register your models here.
admin.site.register(NhanVien)
admin.site.register(HoaDon)
admin.site.register(ChiTietHoaDon)
admin.site.register(KhachHang)
admin.site.register(SanPham)
admin.site.register(KhuyenMai)