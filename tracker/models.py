from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('Food', 'Food'),
        ('Travel', 'Travel'),
        ('shopping', 'shopping'),
        ('Bills', 'Bills'),
        ('Other', 'Other'),
    ]
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    title=models.CharField(max_length=100)
    amount=models.DecimalField(max_digits=12, decimal_places=2)
    category=models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='Other')
    data=models.DateField(auto_now_add=True)

def __str__(self):
    return f"{self.title} - {self.amout}"
