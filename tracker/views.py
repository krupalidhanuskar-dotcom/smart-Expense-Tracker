from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.db.models import Sum
from .models import Expense


# Create your views here.
def register(request):
    if request.method =='POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form=UserCreationForm()
    return render(request, 'tracker/register.html',{'from': form})

@login_required
def dashboard(request):
    if request.method =='POST':
        title=request.POST.get('title')
        amount=request.POST.get('amount')
        category=request.POST.get('category')
        Expense.objects.create(user=request.user, title=title, amount=amount, category=category)
        return redirect('dashboard')

    expenses=Expense.objects.filter(user=request.user).order_by('data')
    total=expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    return render(request,'tracker/dashboard.html',{'expenses': expenses,'total': total})

@login_required
def delete_expense(request, id):
    expense = get_object_or_404(Expense, id=id )
    expense.delete()
    return redirect('dashboard')
