from django.shortcuts import render

# Import Views
from django.views.generic import ListView, DetailView

# Import Models
from App_Shop.models import Product,Category

# Mixins
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q

# Create your views here.

class Home(ListView):
    model = Product
    template_name = 'App_Shop/home1.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.prefetch_related('category')
        return context

class CategoryView(ListView):
    model = Product
    template_name = 'App_Shop/home1.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.filter(pk=self.kwargs['pk'])
        return context

class ProductDetail(LoginRequiredMixin, DetailView):
    model = Product
    template_name = 'App_Shop/product_detail.html'

class SearchView(ListView):
    model = Product
    template_name = 'App_Shop/search_result.html'
    context_object_name = 'products'

    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            return Product.objects.filter(
                Q(name__icontains=query) | Q(preview_text__icontains=query) | Q(detail_text__icontains=query)
            )
        return Product.objects.none()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        return context