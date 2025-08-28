from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Plant(models.Model):
    name=models.CharField(max_length=100)
    
    description=models.CharField(max_length=300)
    images=models.ImageField(upload_to='Images')
    price=models.IntegerField(default=100)
    common_name=models.CharField(max_length=100,default=' ')
    Uses=models.CharField(max_length=300,default=' ')

    def __str__(self):
     return self.name
class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)  # Har user ka ek cart
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}'s Cart"

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE,null=True,blank=True)
    plant = models.ForeignKey(Plant, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.cart.user.username} - {self.plant.name}"
    
