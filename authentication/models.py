from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = 'ADMIN', 'Admin'
        UMKM = 'UMKM', 'UMKM'
        PROGRAMMER = 'PROGRAMMER', 'Programmer'  # <--- Pastikan ini tertulis huruf kapital di kiri
        PERUSAHAAN = 'PERUSAHAAN', 'Perusahaan'
    
    email = models.EmailField(unique=True)
    
    # Perhatikan pemanggilan default-nya: harus mengarah ke Role.PROGRAMMER yang valuenya string 'PROGRAMMER'
    role = models.CharField(
        max_length=20, 
        choices=Role.choices, 
        default=Role.PROGRAMMER
    )
    is_verified = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    class Meta:
        db_table = 'ch_users'

    def __str__(self):
        return f"{self.email} ({self.role})"