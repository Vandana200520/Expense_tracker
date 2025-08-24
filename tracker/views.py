from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib import messages
from .models import Expense
from .forms import ExpenseForm
from django.db.models import Sum

def index(request):
    # show form and recent entries
    form = ExpenseForm(request.POST or None)
    recent = Expense.objects.order_by("-date")[:6]
    total = Expense.objects.aggregate(total=Sum("amount"))["total"] or 0
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Expense added successfully.")
            return redirect(reverse("table"))
        else:
            messages.error(request, "Please fix the errors below.")
    return render(request, "tracker/index.html", {"form": form, "recent": recent, "total": total})

def table(request):
    expenses = Expense.objects.order_by("-date", "-created_at")
    total = expenses.aggregate(total=Sum("amount"))["total"] or 0
    return render(request, "tracker/table.html", {"expenses": expenses, "total": total})

def delete_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    if request.method == "POST":
        expense.delete()
        messages.success(request, "Expense deleted.")
        return redirect("table")
    return render(request, "tracker/delete_confirm.html", {"expense": expense})

def edit_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    form = ExpenseForm(request.POST or None, instance=expense)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Expense updated.")
            return redirect("table")
    return render(request, "tracker/add_expense.html", {"form": form, "edit": True})
