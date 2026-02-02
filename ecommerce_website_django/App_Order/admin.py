from django.contrib import admin
from django.contrib.admin.sites import AlreadyRegistered
from .models import Cart, Order

# Register your models here.

try:
    admin.site.register(Cart)
except AlreadyRegistered:
    pass

class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'ordered', 'paymentId', 'orderId', 'created', 'status']
    list_filter = ['ordered', 'created', 'status']
    list_editable = ['status']

admin.site.register(Order, OrderAdmin)
