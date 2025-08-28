
from django.urls import path
from Plants import views

urlpatterns = [
    
    path('',views.Home,name='Home'),
    path('gallery',views.Gallery,name='Gallery'),
    path('Aboutus',views.Aboutus,name='Aboutus'),
    path('Contactus',views.Contactus,name='Contactus'),
    path('gallery/<int:id>/',views.Detail,name='Detail'),
    path('add_to_cart/<int:id>/',views.AddToCart,name="AddToCart"),
]