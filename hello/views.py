from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import UserPassesTestMixin
from django.contrib.auth.views import LoginView
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, FormView, ListView, UpdateView

from .cart_utils import get_cart, get_cart_items, get_cart_totals, save_cart
from .forms import ClothesForm, LoginForm, RegisterForm
from .models import Clothes, Order, OrderItem, OrderStatus


class StaffRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff


def index(request):
    return render(request, 'hello/index.html')


def catalog(request):
    products = Clothes.objects.filter(is_exists=True).select_related('category')
    return render(request, 'hello/catalog.html', {'products': products})


class RegisterView(FormView):
    form_class = RegisterForm
    template_name = 'hello/auth/register.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)


class UserLoginView(LoginView):
    form_class = LoginForm
    template_name = 'hello/auth/login.html'
    redirect_authenticated_user = True


def logout_view(request):
    logout(request)
    return redirect('index')


class ClothesListView(ListView):
    model = Clothes
    template_name = 'hello/clothes/list.html'
    context_object_name = 'items'
    paginate_by = 10


class ClothesDetailView(DetailView):
    model = Clothes
    template_name = 'hello/clothes/detail.html'
    context_object_name = 'item'


class ClothesCreateView(StaffRequiredMixin, CreateView):
    model = Clothes
    form_class = ClothesForm
    template_name = 'hello/clothes/form.html'
    success_url = reverse_lazy('clothes_list')


class ClothesUpdateView(StaffRequiredMixin, UpdateView):
    model = Clothes
    form_class = ClothesForm
    template_name = 'hello/clothes/form.html'
    success_url = reverse_lazy('clothes_list')


class ClothesDeleteView(StaffRequiredMixin, DeleteView):
    model = Clothes
    template_name = 'hello/clothes/confirm_delete.html'
    context_object_name = 'item'
    success_url = reverse_lazy('clothes_list')


@login_required
def cart_add(request, pk):
    product = get_object_or_404(Clothes, pk=pk, is_exists=True)
    cart = get_cart(request)
    key = str(product.pk)
    cart[key] = cart.get(key, 0) + 1

    response = redirect(request.META.get('HTTP_REFERER', reverse('catalog')))
    save_cart(response, cart)
    return response


@login_required
def cart_view(request):
    items = get_cart_items(request)
    total_count, total_price = get_cart_totals(request)
    return render(request, 'hello/cart.html', {
        'items': items,
        'total_count': total_count,
        'total_price': total_price,
    })


@login_required
def cart_update(request, pk):
    product = get_object_or_404(Clothes, pk=pk)
    cart = get_cart(request)
    key = str(product.pk)
    action = request.POST.get('action')

    if action == 'increase':
        cart[key] = cart.get(key, 0) + 1
    elif action == 'decrease':
        if key in cart:
            cart[key] -= 1
            if cart[key] <= 0:
                cart.pop(key, None)

    response = redirect('cart')
    save_cart(response, cart)
    return response


@login_required
def cart_remove(request, pk):
    cart = get_cart(request)
    cart.pop(str(pk), None)
    response = redirect('cart')
    save_cart(response, cart)
    return response


@login_required
def cart_clear(request):
    response = redirect('cart')
    save_cart(response, {})
    return response


@login_required
def checkout(request):
    items = get_cart_items(request)
    if not items:
        return redirect('catalog')

    total_count, total_price = get_cart_totals(request)

    order = Order.objects.create(
        user=request.user,
        status=OrderStatus.NEW,
        total_price=total_price,
    )
    for item in items:
        OrderItem.objects.create(
            order=order,
            product=item['product'],
            quantity=item['quantity'],
            price=item['product'].price,
        )

    response = redirect('orders_list')
    save_cart(response, {})
    return response


@login_required
def orders_list(request):
    orders = Order.objects.filter(user=request.user).prefetch_related('items__product')
    return render(request, 'hello/orders/list.html', {'orders': orders})
