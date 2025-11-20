from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Tag(models.Model):
    SUPPORT_CHOICES = [
        ('plastic', 'Plastique'),
        ('wood', 'Bois'),
        ('metal', 'Métal'),
    ]
    uid = models.CharField(max_length=20, unique=True, verbose_name="UID du tag")
    name = models.CharField(max_length=100, verbose_name="Nom personnalisé")
    support = models.CharField(max_length=10, choices=SUPPORT_CHOICES, verbose_name="Support")
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='other_tags')
    nft_address = models.CharField(max_length=42, blank=True, null=True, verbose_name="Adresse du NFT")  # Nouveau champ
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.uid})"

