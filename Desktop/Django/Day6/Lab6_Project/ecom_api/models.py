from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    ROLE_ADMIN = 'ADMIN'
    ROLE_SELLER = 'SELLER'
    ROLE_CUSTOMER = 'CUSTOMER'

    ROLE_CHOICES = [
        (ROLE_ADMIN, 'Admin'),
        (ROLE_SELLER, 'Seller'),
        (ROLE_CUSTOMER, 'Customer'),
    ]

    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default=ROLE_CUSTOMER,
        verbose_name='User Role'
    )
    
    def is_admin(self):
        return self.role == self.ROLE_ADMIN

    def is_seller(self):
        return self.role == self.ROLE_SELLER

    def is_customer(self):
        return self.role == self.ROLE_CUSTOMER

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"


class Item(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    seller = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='items')
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'E-commerce Item'

    def __str__(self):
        return self.name