from django import forms

class OrderForm(forms.Form):
    customer_email = forms.EmailField()
    total = forms.DecimalField(max_digits=10, decimal_places=2)
    provider = forms.CharField(max_length=50)
    reference = forms.CharField(max_length=100)
    simulate_error = forms.BooleanField(required=False, help_text="Tick to raise an exception to test rollback")
