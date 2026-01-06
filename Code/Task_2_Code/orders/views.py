from django.shortcuts import render
from django.db import transaction
from .forms import OrderForm
from .models import Order, Payment

@transaction.atomic
def create_order_view(request):
    message = None
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                customer_email=form.cleaned_data['customer_email'],
                total=form.cleaned_data['total']
            )
            Payment.objects.create(
                order=order,
                provider=form.cleaned_data['provider'],
                reference=form.cleaned_data['reference']
            )
            if form.cleaned_data.get('simulate_error'):
                # This will cause the whole transaction to rollback
                raise Exception("Simulated failure: everything should rollback.")
            message = "Order & payment saved atomically!"
    else:
        form = OrderForm()
    return render(request, "order.html", {"form": form, "message": message})
