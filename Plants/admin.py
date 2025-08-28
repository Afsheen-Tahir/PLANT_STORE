from django.contrib import admin
from .models import Plant,CartItem,Cart
# Register your models here.

class Display(admin.ModelAdmin):
    list_display=('name','price','common_name')
    
# Number of extra blank forms
class Carts(admin.ModelAdmin):
    list_display=('cart','plant','quantity')
   
class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 1

class CartAdmin(admin.ModelAdmin):
    inlines = [CartItemInline]


admin.site.register(Cart, CartAdmin)
admin.site.register(CartItem, Carts)
admin.site.register(Plant,Display)

