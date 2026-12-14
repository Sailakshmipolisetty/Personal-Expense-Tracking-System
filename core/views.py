
from django.db.models import Sum
from decimal import Decimal

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserChangeForm
from django.contrib.auth.forms import UserCreationForm

from .models import Transaction, Budget
from .forms import TransactionForm, BudgetForm,ProfileForm
from django.utils import timezone
import calendar
import csv
from django.http import HttpResponse
from django.contrib import messages
# Dashboard
@login_required
def home(request):

    print("EXPENSE TRACKER HOME VIEW IS RUNNING")

    transactions = Transaction.objects.filter(user=request.user)
    budgets = Budget.objects.filter(user=request.user)

    # Debug: display all transactions
    print("ALL USER TRANSACTIONS:", list(
        transactions.values(
            'title',
            'transaction_type',
            'category',
            'amount'
        )
    ))

    # Calculate spending and remaining budget
    for budget in budgets:

        spent = transactions.filter(
            transaction_type='expense',
            category=budget.category,
            date__month=budget.month,
            date__year=budget.year
        ).aggregate(total=Sum('amount'))['total'] or Decimal('0.00')

        budget.spent = spent
        budget.remaining = budget.amount - spent

        if budget.amount > 0:
            budget.percentage = min(
                (spent / budget.amount) * 100,
                100
            )
        else:
            budget.percentage = 0

    # Calculate total income
    income = transactions.filter(
        transaction_type='income'
    ).aggregate(total=Sum('amount'))['total'] or Decimal('0.00')

    # Calculate total expenses
    expenses = transactions.filter(
        transaction_type='expense'
    ).aggregate(total=Sum('amount'))['total'] or Decimal('0.00')

    # Calculate expenses category-wise
    expense_by_category = list(
        transactions.filter(
            transaction_type='expense'
        ).values('category').annotate(
            total=Sum('amount')
        ).order_by('-total')
    )

    # Convert Decimal amounts into float values
    for item in expense_by_category:
        item['total'] = float(item['total'])

    print("EXPENSE ANALYTICS DATA:", expense_by_category)

    # Calculate balance
    balance = income - expenses

    # Get transaction history
    transaction_history = transactions.order_by('-date', '-id')

    # Dashboard data
    context = {
        'income': income,
        'expenses': expenses,
        'balance': balance,
        'transaction_history': transaction_history,
        'budgets': budgets,
        'logged_in_user': request.user.username,
        'expense_by_category': expense_by_category,
    }

    return render(request, 'core/home.html', context)


# Add Transaction
@login_required
def add_transaction(request):

    if request.method == 'POST':

        title = request.POST.get('title')
        amount = request.POST.get('amount')
        transaction_type = request.POST.get('transaction_type')
        category = request.POST.get('category')
        date = request.POST.get('date')
        description = request.POST.get('description')

        Transaction.objects.create(
            user=request.user,
            title=title,
            amount=amount,
            transaction_type=transaction_type,
            category=category,
            date=date,
            description=description
        )

        return redirect('home')

    return render(request, 'core/add_transaction.html')


# User Registration
def register(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {
        'form': form
    })


# Delete Transaction
@login_required
def delete_transaction(request, transaction_id):

    if request.method == 'POST':

        transaction = get_object_or_404(
            Transaction,
            id=transaction_id,
            user=request.user
        )

        transaction.delete()

    return redirect('home')


# Edit Transaction
@login_required
def edit_transaction(request, transaction_id):

    transaction = get_object_or_404(
        Transaction,
        id=transaction_id,
        user=request.user
    )

    if request.method == 'POST':

        form = TransactionForm(
            request.POST,
            instance=transaction
        )

        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = TransactionForm(instance=transaction)

    return render(
        request,
        'core/edit_transaction.html',
        {'form': form}
    )


# Add Budget
@login_required
def add_budget(request):

    if request.method == 'POST':

        form = BudgetForm(request.POST)

        if form.is_valid():

            budget = form.save(commit=False)
            budget.user = request.user
            budget.save()

            return redirect('home')

    else:
        form = BudgetForm()

    return render(
        request,
        'core/add_budget.html',
        {'form': form}
    )


@login_required
def monthly_reports(request):

    today = timezone.localdate()

    month = int(request.GET.get('month', today.month))
    year = int(request.GET.get('year', today.year))

    # Get transactions for the logged-in user
    transactions = Transaction.objects.filter(
        user=request.user,
        date__month=month,
        date__year=year
    )

    # Calculate monthly income
    income = transactions.filter(
        transaction_type='income'
    ).aggregate(total=Sum('amount'))['total'] or Decimal('0.00')

    # Calculate monthly expenses
    expenses = transactions.filter(
        transaction_type='expense'
    ).aggregate(total=Sum('amount'))['total'] or Decimal('0.00')

    # Calculate monthly savings
    savings = income - expenses

    # Category-wise expense breakdown
    expense_by_category = list(
        transactions.filter(
            transaction_type='expense'
        ).values('category').annotate(
            total=Sum('amount')
        ).order_by('-total')
    )
    for item in expense_by_category:
        item['total'] = float(item['total'])


    context = {
        'income': income,
        'expenses': expenses,
        'savings': savings,
        'month': month,
        'year': year,
        'expense_by_category': expense_by_category,
        'months': [(i, calendar.month_name[i]) for i in range(1, 13)],
    }

    return render(
        request,
        'core/monthly_reports.html',
        context
    )


@login_required
def export_transactions(request):

    today = timezone.localdate()

    month = int(request.GET.get('month', today.month))
    year = int(request.GET.get('year', today.year))

    transactions = Transaction.objects.filter(
        user=request.user,
        date__month=month,
        date__year=year
    ).order_by('-date')

    response = HttpResponse(
        content_type='text/csv'
    )

    response['Content-Disposition'] = (
        'attachment; filename="expense_tracker_transactions.csv"'
    )

    writer = csv.writer(response)

    writer.writerow([
        'Title',
        'Amount',
        'Type',
        'Category',
        'Date',
        'Description'
    ])

    for transaction in transactions:
        writer.writerow([
            transaction.title,
            transaction.amount,
            transaction.transaction_type,
            transaction.category,
            transaction.date,
            transaction.description
        ])

    return response


@login_required
def profile(request):

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')

    else:
        form = ProfileForm(instance=request.user)

    return render(
        request,
        'core/profile.html',
        {'form': form}
    )