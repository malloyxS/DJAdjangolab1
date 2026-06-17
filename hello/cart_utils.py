import json

from .models import Clothes

CART_COOKIE = 'cart'
CART_MAX_AGE = 60 * 60 * 24 * 7


def get_cart(request) -> dict[str, int]:
    raw = request.COOKIES.get(CART_COOKIE, '{}')
    try:
        cart = json.loads(raw)
        return {str(k): int(v) for k, v in cart.items() if int(v) > 0}
    except (json.JSONDecodeError, ValueError, TypeError):
        return {}


def save_cart(response, cart: dict[str, int]) -> None:
    response.set_cookie(
        CART_COOKIE,
        json.dumps(cart),
        max_age=CART_MAX_AGE,
    )


def get_cart_items(request) -> list[dict]:
    cart = get_cart(request)
    if not cart:
        return []

    items = []
    clothes_map = Clothes.objects.in_bulk([int(pk) for pk in cart.keys()])

    for pk, qty in cart.items():
        product = clothes_map.get(int(pk))
        if product is None:
            continue
        items.append({
            'product': product,
            'quantity': qty,
            'sum': product.price * qty,
        })

    return items


def get_cart_totals(request) -> tuple[int, float]:
    items = get_cart_items(request)
    total_count = sum(item['quantity'] for item in items)
    total_price = sum(item['sum'] for item in items)
    return total_count, total_price
