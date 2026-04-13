from django.contrib.auth.models import Group, User
from .models import NhanVien, HoaDon, ChiTietHoaDon, KhachHang, SanPham, KhuyenMai
from rest_framework import serializers


class NhanVien(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = NhanVien
        fields = ["Ma_nv", "Ten_nv", "Email", "Sdt"]
        
class HoaDon(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = HoaDon
        fields = ["Ma_hd", "Ma_nv", "Ngay_hd", "Tong_tien"]
        
class ChiTietHoaDon(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = ChiTietHoaDon
        fields = ["Ma_hd", "Ma_sp", "So_luong", "Don_gia"]
        
class KhachHang(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = KhachHang
        fields = ["Ma_kh", "Ten_kh", "Email", "Sdt"]
        
class SanPham(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = SanPham
        fields = ["Ma_sp", "Ten_sp", "Don_gia"]
        
class KhuyenMai(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = KhuyenMai
        fields = ["Ma_km", "Ten_km", "Giam_gia", "Ngay_bat_dau", "Ngay_ket_thuc", 
        "So_tien_toi_thieu", "Giam_gia_toi_da", "So_lan_su_dung_toi_da", "So_lan_da_su_dung", 
        "Trang_thai"]


class GroupSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Group
        fields = ["url", "name"]