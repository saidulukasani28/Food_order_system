from django.http import HttpResponse, JsonResponse
from django.shortcuts import render,redirect
from django.urls import reverse
from .models import Food, Order, OrderItem
# Create your views here.

from django.db.models import Q

def home(request):

    search = request.GET.get("search", "")

    foods = Food.objects.filter(Available=True)

    if search:
        foods = foods.filter(
            Q(Item_name__icontains=search) |
            Q(Description__icontains=search)
        )

    context = {
        "foods": foods
    }

    return render(request, "index.html", context)


def cart(request):

    cart = request.session.get("cart", {})

    cart_items = []

    total = 0

    for food_id, quantity in cart.items():

        food = Food.objects.get(id=food_id)

        subtotal = food.Price * quantity

        total += subtotal

        cart_items.append({
            "food": food,
            "quantity": quantity,
            "subtotal": subtotal
        })

    return render(request, "cart.html", {
        "cart_items": cart_items,
        "total": total
    })




def add_to_cart(request, id):

    if request.method == "POST":

        cart = request.session.get("cart", {})

        id = str(id)

        if id in cart:
            cart[id] += 1
        else:
            cart[id] = 1

        request.session["cart"] = cart
        request.session.modified = True

        total_items = sum(cart.values())

        return JsonResponse({
            "success": True,
            "cart_count": total_items
        })

    return JsonResponse({
        "success": False
    }, status=400)


def remove_from_cart(request, id):

    cart = request.session.get("cart", {})

    id = str(id)

    if id in cart:
        del cart[id]

    request.session["cart"] = cart

    return redirect("cart")

def update_cart(request, id):

    action = request.GET.get("action")

    cart = request.session.get("cart", {})

    id = str(id)

    if id in cart:

        if action == "increase":
            cart[id] += 1

        elif action == "decrease":

            cart[id] -= 1

            if cart[id] <= 0:
                del cart[id]

    request.session["cart"] = cart

    return redirect("cart")

def place_order(request):

    cart = request.session.get("cart", {})

    if not cart:
        return redirect("menu")

    if request.method == "POST":

        customer_name = request.POST.get("customer_name")
        phone_number = request.POST.get("phone_number")

        total = 0

        for food_id, quantity in cart.items():

            food = Food.objects.get(id=food_id)

            total += food.Price * quantity

        order = Order.objects.create(
            coustomer_name=customer_name,
            phone_number=phone_number,
            total_ammount=total
        )

        for food_id, quantity in cart.items():

            food = Food.objects.get(id=food_id)

            OrderItem.objects.create(
                order=order,
                food=food,
                quantity=quantity,
                unit_price=food.Price
            )

        request.session["cart"] = {}

        return redirect("order_history")

    return render(request, "place_order.html")

def order_history(request):
    orders = Order.objects.prefetch_related("items__food").order_by("-order_date")

    return render(request, "order_history.html", {
        "orders": orders
    })