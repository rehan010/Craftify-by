from django.urls import path
from App_Payment import views

app_name = 'App_Payment'

urlpatterns = [
    path('checkout/', views.checkout, name='checkout'),
    path('pay-cod/', views.cod_payment, name='cod'),
    path('order/', views.order_view, name='orders'),
]