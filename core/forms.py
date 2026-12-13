
from django import forms
from .models import Transaction, Budget
from django.contrib.auth.models import User


CATEGORY_CHOICES = [
    ('Food', 'Food'),
    ('Shopping', 'Shopping'),
    ('Travel', 'Travel'),
    ('Bills', 'Bills'),
    ('Salary', 'Salary'),
    ('Other', 'Other'),
]


class TransactionForm(forms.ModelForm):

    category = forms.ChoiceField(
        choices=CATEGORY_CHOICES,
        widget=forms.Select()
    )

    class Meta:
        model = Transaction
        fields = [
            'title',
            'amount',
            'transaction_type',
            'category',
            'date',
            'description',
        ]

        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }


class BudgetForm(forms.ModelForm):

    class Meta:
        model = Budget
        fields = [
            'category',
            'amount',
            'month',
            'year',
        ]




class ProfileForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ['username', 'email']