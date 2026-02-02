from django.shortcuts import render, HttpResponseRedirect, redirect
from django.urls import reverse
from django.contrib import messages

# Models and forms
from App_Order.models import Order, Cart
from App_Payment.forms import BillingForm
from App_Payment.models import BillingAddress

from django.contrib.auth.decorators import login_required
from decimal import Decimal

# Create your views here.

@login_required
def checkout(request):
    saved_address = BillingAddress.objects.get_or_create(user=request.user)[0]
    
    # Auto-fill from profile if billing address is empty
    if not saved_address.is_fully_filled(): 
        profile = request.user.profile
        if not saved_address.email:
            saved_address.email = request.user.email
        if not saved_address.address and profile.address_1:
            saved_address.address = profile.address_1
        if not saved_address.city and profile.city:
            saved_address.city = profile.city
        if not saved_address.zipcode and profile.zipcode:
            saved_address.zipcode = profile.zipcode
        if not saved_address.country and profile.country:
            saved_address.country = profile.country
        saved_address.save()

    form = BillingForm(instance=saved_address)
    if request.method == 'POST':
        form = BillingForm(request.POST, instance=saved_address)
        if form.is_valid():
            form.save()
            form = BillingForm(instance=saved_address)
            messages.success(request, 'Shipping address saved!')
            return HttpResponseRedirect('/payment/checkout/')
    order_qs = Order.objects.filter(user=request.user, ordered=False)
    order_items = order_qs[0].orderitems.all()
    order_total = order_qs[0].get_totals()
    return render(request, 'App_Payment/checkout.html', context={ 'form':form, 'order_items':order_items, 'order_total':order_total, 'saved_address':saved_address})

@login_required
def cod_payment(request):
    saved_address = BillingAddress.objects.get_or_create(user=request.user)
    saved_address = saved_address[0]
    if not saved_address.is_fully_filled():
        messages.info(request, 'Please complete shipping address!')
        return redirect('App_Payment:checkout')

    order_qs = Order.objects.filter(user=request.user, ordered=False)
    if order_qs.exists():
        order = order_qs[0]
        order.ordered = True
        order.paymentId = 'COD'
        order.status = 'Processing' # Explicitly set default status
        order.orderId = f"COD-{request.user.id}-{order.id}"
        order.save()
        
        cart_items = Cart.objects.filter(user=request.user, purchased=False)
        for item in cart_items:
            item.purchased = True
            item.save()
            
        messages.success(request, "Order placed successfully!")
        return redirect('App_Payment:orders')
    else:
        messages.warning(request, "You don't have any active order!")
        return redirect('App_Shop:home')

@login_required
def order_view(request):
    try:
        orders = Order.objects.filter(user=request.user, ordered=True).order_by('-created')
        context = {'orders':orders}
        return render(request, 'App_Payment/order.html', context)
    except:
        messages.warning(request, 'You do not have an active order!')
        return redirect('App_Shop:home')
