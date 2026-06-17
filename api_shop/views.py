from rest_framework import status, viewsets
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view
from rest_framework.filters import SearchFilter
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from hello.forms import ClothesForm, LoginForm, RegisterForm
from hello.models import Category, Clothes, Collection, Order, OrderItem

from .permissions import IsOwnerOrStaffReadOnly, IsStaffOrReadOnly
from .serializers import (
    CategorySerializer,
    ClothesSerializer,
    CollectionSerializer,
    OrderItemSerializer,
    OrderSerializer,
)


def form_fields(form):
    """Список полей формы для GET-страницы browsable API."""
    return {name: '' for name in form.fields}


@api_view(['GET'])
def api_root(request):
    base = request.build_absolute_uri
    return Response({
        'register': base('register/'),
        'login': base('login/'),
        'categories': base('categories/'),
        'collections': base('collections/'),
        'clothes': base('clothes/'),
        'orders': base('orders/'),
        'order-items': base('order-items/'),
    })


class RegisterAPIView(APIView):
    """Регистрация через hello/forms.py → RegisterForm."""
    permission_classes = [AllowAny]

    def get(self, request):
        return Response(form_fields(RegisterForm()))

    def post(self, request):
        form = RegisterForm(data=request.data)
        if not form.is_valid():
            return Response(form.errors, status=status.HTTP_400_BAD_REQUEST)
        user = form.save()
        token, _ = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'username': user.username,
        }, status=status.HTTP_201_CREATED)


class LoginAPIView(APIView):
    """Вход через hello/forms.py → LoginForm."""
    permission_classes = [AllowAny]

    def get(self, request):
        return Response(form_fields(LoginForm()))

    def post(self, request):
        form = LoginForm(data=request.data)
        if not form.is_valid():
            return Response(form.errors, status=status.HTTP_400_BAD_REQUEST)
        user = form.get_user()
        token, _ = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'username': user.username,
        })


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsStaffOrReadOnly]
    filter_backends = [SearchFilter]
    search_fields = ['name', 'description']


class CollectionViewSet(viewsets.ModelViewSet):
    queryset = Collection.objects.all()
    serializer_class = CollectionSerializer
    permission_classes = [IsStaffOrReadOnly]
    filter_backends = [SearchFilter]
    search_fields = ['name', 'description']


class ClothesViewSet(viewsets.ModelViewSet):
    """CRUD по полям из ClothesForm."""
    queryset = Clothes.objects.select_related('category').prefetch_related('collection')
    serializer_class = ClothesSerializer
    permission_classes = [IsStaffOrReadOnly]
    filter_backends = [SearchFilter]
    search_fields = ['name', 'category__name']

    def create(self, request, *args, **kwargs):
        form = ClothesForm(data=request.data, files=request.FILES)
        if not form.is_valid():
            return Response(form.errors, status=status.HTTP_400_BAD_REQUEST)
        clothes = form.save()
        return Response(
            ClothesSerializer(clothes).data,
            status=status.HTTP_201_CREATED,
        )

    def update(self, request, *args, **kwargs):
        clothes = self.get_object()
        form = ClothesForm(
            data=request.data,
            files=request.FILES,
            instance=clothes,
        )
        if not form.is_valid():
            return Response(form.errors, status=status.HTTP_400_BAD_REQUEST)
        clothes = form.save()
        return Response(ClothesSerializer(clothes).data)


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsOwnerOrStaffReadOnly]
    filter_backends = [SearchFilter]
    search_fields = ['status', 'user__username']

    def get_queryset(self):
        qs = Order.objects.select_related('user')
        if self.request.user.is_staff:
            return qs
        return qs.filter(user=self.request.user)


class OrderItemViewSet(viewsets.ModelViewSet):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer
    permission_classes = [IsOwnerOrStaffReadOnly]
    filter_backends = [SearchFilter]
    search_fields = ['product__name', 'order__id']

    def get_queryset(self):
        qs = OrderItem.objects.select_related('order', 'product')
        if self.request.user.is_staff:
            return qs
        return qs.filter(order__user=self.request.user)
