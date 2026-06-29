from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from products.models import Product, ProductVariant
from accounts.models import CustomerProfile
from .models import Cart, CartItem

@login_required
def cart_view(request):
    customer = get_object_or_404(CustomerProfile, user=request.user)
    cart, _ = Cart.objects.get_or_create(customer=customer)
    items = CartItem.objects.filter(cart=cart)

    for item in items:
        item.subtotal = item.variant.product.price * item.quantity

    total = sum(item.subtotal for item in items)

    return render(request, "carts/cart.html", {"items": items, "total": total})



@login_required
def cart_add(request, variant_id):
    variant = get_object_or_404(ProductVariant, id=variant_id)
    customer, _ = CustomerProfile.objects.get_or_create(user=request.user)
    cart, _ = Cart.objects.get_or_create(customer=customer)

    if request.method == "POST":
        quantity = int(request.POST.get("quantity", 1))
        cart_item, created = CartItem.objects.get_or_create(cart=cart, variant=variant)
        if not created:
            cart_item.quantity += quantity
        else:
            cart_item.quantity = quantity
        cart_item.save()
    return redirect("cart_view")


@login_required
def cart_remove(request, item_id):
    customer = get_object_or_404(CustomerProfile, user=request.user)
    cart = get_object_or_404(Cart, customer=customer)
    cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
    cart_item.delete()
    return redirect("cart_view")

@login_required
def cart_update(request, item_id):
    customer = get_object_or_404(CustomerProfile, user=request.user)
    cart = get_object_or_404(Cart, customer=customer)
    cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)

    if request.method == "POST":
        quantity = int(request.POST.get("quantity", 1))
        cart_item.quantity = quantity
        cart_item.save()
    return redirect("cart_view")

