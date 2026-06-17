from django.urls import include, path
from rest_framework.routers import SimpleRouter

from .views import (
    CategoryViewSet,
    ClothesViewSet,
    CollectionViewSet,
    LoginAPIView,
    OrderItemViewSet,
    OrderViewSet,
    RegisterAPIView,
    api_root,
)

router = SimpleRouter()
router.register('categories', CategoryViewSet)
router.register('collections', CollectionViewSet)
router.register('clothes', ClothesViewSet)
router.register('orders', OrderViewSet)
router.register('order-items', OrderItemViewSet)

urlpatterns = [
    path('', api_root, name='api-root'),
    path('register/', RegisterAPIView.as_view(), name='api_register'),
    path('login/', LoginAPIView.as_view(), name='api_login'),
    path('', include(router.urls)),
]
