from django.contrib import admin
from .models import Product, ProductCategory, DedicationMessage, Order

admin.site.register(Product)
admin.site.register(ProductCategory)
admin.site.register(DedicationMessage)
admin.site.register(Order)

# Register your models here.
