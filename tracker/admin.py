from django.contrib import admin
from .models import Expense

# Register your models here.
@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display=('tittle', 'amout', 'category', 'user', 'data')
    list_display=('category', 'data' )
    search_fields=('title',)