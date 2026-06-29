from django.db import models
from shared.models import TimestampMixin
from accounts.models import CustomerProfile
from products.models import ProductVariant

# Create your models here.
class Cart(TimestampMixin):
    customer = models.ForeignKey(to=CustomerProfile, on_delete=models.CASCADE, related_name='carts')

    def __str__(self):
        return f"Cart for {self.customer.user.first_name}_{self.customer.user.last_name}"
    
class CartItem(TimestampMixin):
    cart= models.ForeignKey(to=Cart, on_delete=models.CASCADE, related_name='cart_items')
    variant = models.ForeignKey(to=ProductVariant, on_delete=models.CASCADE, related_name='cart_items')
    quantity = models.PositiveIntegerField(default=1)


    def __str__(self):
        return f"{self.quantity} X {self.variant.product.product_name}"