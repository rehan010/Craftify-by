from django import forms
from App_Payment.models import BillingAddress

class BillingForm(forms.ModelForm):
    class Meta:
        model = BillingAddress
        fields = ['email', 'address', 'zipcode', 'city', 'country']
        widgets = {
            'email': forms.TextInput(attrs={'class': 'w-full px-4 py-3 rounded-sm bg-stone-50 border-transparent focus:border-art-terra focus:bg-white focus:ring-0 text-sm transition font-sans placeholder-stone-400', 'placeholder': 'Email Address'}),
            'address': forms.TextInput(attrs={'class': 'w-full px-4 py-3 rounded-sm bg-stone-50 border-transparent focus:border-art-terra focus:bg-white focus:ring-0 text-sm transition font-sans placeholder-stone-400', 'placeholder': 'Shipping Address'}),
            'zipcode': forms.TextInput(attrs={'class': 'w-full px-4 py-3 rounded-sm bg-stone-50 border-transparent focus:border-art-terra focus:bg-white focus:ring-0 text-sm transition font-sans placeholder-stone-400', 'placeholder': 'Zip/Postal Code'}),
            'city': forms.TextInput(attrs={'class': 'w-full px-4 py-3 rounded-sm bg-stone-50 border-transparent focus:border-art-terra focus:bg-white focus:ring-0 text-sm transition font-sans placeholder-stone-400', 'placeholder': 'City'}),
            'country': forms.TextInput(attrs={'class': 'w-full px-4 py-3 rounded-sm bg-stone-50 border-transparent focus:border-art-terra focus:bg-white focus:ring-0 text-sm transition font-sans placeholder-stone-400', 'placeholder': 'Country'}),
        }