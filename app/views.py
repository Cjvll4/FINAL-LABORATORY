from django.contrib.auth.mixins import UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.shortcuts import render
from django.db.models import Sum
from django.urls import reverse_lazy
from django.views.generic import TemplateView, View
from django.contrib.auth import get_user_model
from .models import Product, ProductCategory

User = get_user_model()

# ------------------ Basic pages ------------------
class HomePageView(TemplateView):
    template_name = 'app/home.html'

class AboutPageView(TemplateView):
    template_name = 'app/about.html'

class LivingPageView(TemplateView):
    template_name = 'app/living.html'

class DepartedPageView(TemplateView):
    template_name = 'app/departed.html'

class ContactPageView(TemplateView):
    template_name = 'app/contact.html'

class CartPageView(TemplateView):
    template_name = 'app/cart.html'

class HeartPageView(TemplateView):
    template_name = 'app/heart.html'

class BuyNotificationView(View):
    template_name = 'app/buy_notification.html'
    def get(self, request):
        return render(request, self.template_name)


class ProductListView(ListView):
    model = Product
    context_object_name = "products"
    template_name = 'app/product_list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        query = self.request.GET.get('q', '')
        if query:
            filtered_products = Product.objects.filter(name__icontains=query)
        else:
            filtered_products = Product.objects.all()

        context['products'] = filtered_products
        context['total_products'] = filtered_products.count()
        context['total_users'] = filtered_products.values('user').distinct().count()
        context['sum_product_price'] = filtered_products.aggregate(Sum('price'))['price__sum'] or 0
        context['search_query'] = query
        return context

class ProductDetailView(DetailView):
    model = Product
    context_object_name = 'product'
    template_name = 'app/product_detail.html'


class AdminRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff

    def handle_no_permission(self):
        from django.shortcuts import redirect
        return redirect('home')

class ProductCreateView(AdminRequiredMixin, CreateView):
    model = Product
    fields = ['name', 'description', 'product_type', 'category', 'price', 'image']
    template_name = 'app/product_create.html'

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = ProductCategory.objects.all()
        return context

class ProductUpdateView(AdminRequiredMixin, UpdateView):
    model = Product
    fields = ['name', 'description', 'product_type', 'category', 'price', 'image']
    template_name = 'app/product_update.html'

class ProductDeleteView(AdminRequiredMixin, DeleteView):
    model = Product
    template_name = 'app/product_delete.html'
    success_url = reverse_lazy('products')
