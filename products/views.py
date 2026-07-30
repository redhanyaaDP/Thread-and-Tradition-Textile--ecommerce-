from django.shortcuts import render
from .models import Product
from django.shortcuts import redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib.auth import logout
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from .models import Product, Order
from .models import Order


def home(request):
    products = Product.objects.all()

    cart = request.session.get('cart', {})
    cart_count = len(cart)

    return render(request, 'products/home.html', {
        'products': products,
        'cart_count': cart_count
    })
def category_view(request, category_name):
    products = Product.objects.filter(category__iexact=category_name)

    cart = request.session.get('cart', {})
    cart_count = sum(cart.values())

    return render(request, 'products/home.html', {
        'products': products,
        'cart_count': cart_count
    })

def add_to_cart(request, product_id):

    cart = request.session.get('cart', {})

    meters = int(request.GET.get('meters', 1))

    if str(product_id) in cart:
        cart[str(product_id)] += meters
    else:
        cart[str(product_id)] = meters

    request.session['cart'] = cart

    return redirect('home')
def view_cart(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0

    for key, value in cart.items():
        product = Product.objects.get(id=key)

        if isinstance(value, int):
            meters = value
        else:
            meters = value['meters']

        price = product.price_per_meter * meters
        total += price

        cart_items.append({
            'product': product,
            'meters': meters,
            'price': price
        })

    return render(request, 'products/cart.html', {
        'cart_items': cart_items,
        'total': total
    })

        
def clear_cart(request):
    request.session['cart'] = []
    return redirect('home')
def remove_from_cart(request, product_id):

    cart = request.session.get('cart', {})

    product_id = str(product_id)   # VERY IMPORTANT

    if product_id in cart:
        del cart[product_id]

    request.session['cart'] = cart

    return redirect('view_cart')

def custom_login(request):

    if request.method == 'POST':
        username_input = request.POST['username']
        password = request.POST['password']

        user = None

        # If email is entered
        if '@' in username_input:
            users = User.objects.filter(email=username_input)

            if users.exists():
                user_obj = users.first()   # take first user safely
                username_input = user_obj.username

        user = authenticate(request, username=username_input, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'products/login.html', {
                'error': 'Invalid credentials'
            })

    return render(request, 'products/login.html')
def custom_logout(request):
    logout(request)
    return redirect('home')   # goes back to homepage

def signup(request):

    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        # Check if user already exists
        if User.objects.filter(username=username).exists():
            return render(request, 'products/signup.html', {
                'error': 'Phone number already registered'
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()

        return redirect('login')

    return render(request, 'products/signup.html')

def place_order(request):

    cart = request.session.get('cart', {})

    if not cart:
        return redirect('view_cart')

    items = []
    total = 0

    for product_id, meters in cart.items():
        product = Product.objects.get(id=product_id)
        price = product.price_per_meter * meters
        total += price

        items.append(f"{product.name} - {meters}m")

    items_str = ", ".join(items)

    # SAVE ORDER
    Order.objects.create(
        user=request.user,
        items=items_str,
        total_price=total
    )

    # CLEAR CART
    request.session['cart'] = {}

    return render(request, 'products/order_success.html', {
        'total': total
    })
def order_history(request):

    if not request.user.is_authenticated:
        return redirect('login')

    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'products/order_history.html', {
        'orders': orders
    })
def update_cart(request, id, action):
    cart = request.session.get('cart', {})
    product_id = str(id)

    if product_id in cart:

        # old cart format = integer
        if isinstance(cart[product_id], int):
            meters = cart[product_id]
        else:
            meters = cart[product_id]["meters"]

        if action == "increase":
            meters += 1

        elif action == "decrease":
            meters -= 1

        if meters <= 0:
            del cart[product_id]
        else:
            cart[product_id] = {"meters": meters}

    request.session['cart'] = cart
    return redirect('/cart/')