from django.db import models

# Create your models here.


class NhanVien(models.Model):
    Ma_nv = models.CharField(max_length=10, primary_key=True)
    Ten_nv = models.CharField(max_length=100)
    Email = models.EmailField()
    Sdt = models.CharField(max_length=15)

    def __str__(self):
        return self.Ten_nv
    
class HoaDon(models.Model):
    Ma_hd = models.CharField(max_length=10, primary_key=True)
    Ma_nv = models.ForeignKey(NhanVien, on_delete=models.CASCADE)
    Ngay_hd = models.DateField()
    Tong_tien = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return self.Ma_hd
    
class ChiTietHoaDon(models.Model):
    Ma_hd = models.ForeignKey(HoaDon, on_delete=models.CASCADE)
    Ma_sp = models.CharField(max_length=10)
    So_luong = models.IntegerField()
    Don_gia = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return f"{self.Ma_hd} - {self.Ma_sp}"

class KhachHang(models.Model):
    Ma_kh = models.CharField(max_length=10, primary_key=True)
    Ten_kh = models.CharField(max_length=100)
    Email = models.EmailField()
    Sdt = models.CharField(max_length=15)
    def __str__(self):
        return self.Ten_kh
    
class SanPham(models.Model):
    Ma_sp = models.CharField(max_length=10, primary_key=True)
    Ten_sp = models.CharField(max_length=100)
    Don_gia = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return self.Ten_sp
    
class KhuyenMai(models.Model):
    MA_KM_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('expired', 'Expired'),
    ]
    Ma_km = models.CharField(max_length=10, primary_key=True)
    Ten_km = models.CharField(max_length=100)
    Giam_gia = models.DecimalField(max_digits=5, decimal_places=2)
    Ngay_bat_dau = models.DateField()
    Ngay_ket_thuc = models.DateField()
    So_tien_toi_thieu = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    Giam_gia_toi_da = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    So_lan_su_dung_toi_da = models.IntegerField(null=True, blank=True)
    So_lan_da_su_dung = models.IntegerField(default=0)
    Trang_thai = models.CharField(max_length=10, choices=MA_KM_CHOICES, default='active')
    
    def __str__(self):
        return self.Ten_km
    
    def is_valid(self):
        from django.utils import timezone
        today = timezone.now().date()
        
        # Check status
        if self.Trang_thai != 'active':
            return False
        
        # Check date range
        if today < self.Ngay_bat_dau or today > self.Ngay_ket_thuc:
            return False
        
        # Check usage limit
        if self.So_lan_su_dung_toi_da and self.So_lan_da_su_dung >= self.So_lan_su_dung_toi_da:
            return False
        
        if self.So_tien_toi_thieu < 0:
            return False
        
        if self.Giam_gia < 0:
            return False
        
        return True
    
    def can_apply_to(self, tong_tien):
        if not self.is_valid():
            return False
        
        # Check minimum purchase amount
        if tong_tien < self.So_tien_toi_thieu:
            return False
        
        # if tong_tien > 10.000000:
        #     return tong_tien - (tong_tien * 0.05)

        # elif tong_tien > 20.000000:
        #     return tong_tien - (tong_tien * 0.10)
        