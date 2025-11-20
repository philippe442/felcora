from django.db import models
from django.contrib.auth.models import User


class NFCTag(models.Model):
    uid = models.CharField(max_length=32, unique=True)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    SUPPORT_CHOICES = [
        ('plastique', 'Plastique'),
        ('bois', 'Bois'),
        ('metal', 'Métal'),
    ]
    support_type = models.CharField(max_length=20, choices=SUPPORT_CHOICES)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='nfc_tags')
    is_for_sale = models.BooleanField(default=False)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    nft_address = models.CharField(max_length=42, blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.uid})"

class Space(models.Model):
    name = models.CharField(max_length=100)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='spaces')
    tags = models.ManyToManyField(NFCTag, blank=True, related_name='spaces')

    def __str__(self):
        return f"{self.name} (propriétaire: {self.owner.username})"


