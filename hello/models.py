from django.conf import settings
from django.db import models

MAX_LENGTH = 255


class OrderStatus(models.TextChoices):
    NEW = 'new', 'Новый'
    PROCESSING = 'processing', 'В обработке'
    COMPLETED = 'completed', 'Выполнен'


class Category(models.Model):
    name = models.CharField(
        max_length=MAX_LENGTH,
        verbose_name='Наименование категории',
    )
    description = models.TextField(
        null=True,
        blank=True,
        verbose_name='Описание',
    )

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self) -> str:
        return self.name


class Collection(models.Model):
    name = models.CharField(
        max_length=MAX_LENGTH,
        verbose_name='Наименование коллекции',
    )
    description = models.TextField(
        null=True,
        blank=True,
        verbose_name='Описание',
    )

    class Meta:
        verbose_name = 'Коллекция'
        verbose_name_plural = 'Коллекции'

    def __str__(self) -> str:
        return self.name


class Clothes(models.Model):
    name = models.CharField(
        max_length=MAX_LENGTH,
        verbose_name='Наименование комплектующего',
    )
    price = models.FloatField(verbose_name='Цена (руб.)')
    size = models.PositiveIntegerField(default=180, verbose_name='Размер (рост, см)')
    photo = models.ImageField(
        upload_to='image/%Y/%m/%d',
        null=True,
        blank=True,
        verbose_name='Фото',
    )
    create_date = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания',
    )
    is_exists = models.BooleanField(
        default=True,
        verbose_name='В наличии',
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        verbose_name='Категория',
    )
    collection = models.ManyToManyField(
        Collection,
        blank=True,
        verbose_name='Коллекции',
    )

    class Meta:
        verbose_name = 'Комплектующее скафандра'
        verbose_name_plural = 'Комплектующие скафандра'

    def __str__(self) -> str:
        return self.name


class Order(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name='Пользователь',
    )
    status = models.CharField(
        max_length=20,
        choices=OrderStatus.choices,
        default=OrderStatus.NEW,
        verbose_name='Статус',
    )
    total_price = models.FloatField(verbose_name='Итоговая стоимость')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата заказа')

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f'Заказ №{self.pk} — {self.user.username}'


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name='Заказ',
    )
    product = models.ForeignKey(
        Clothes,
        on_delete=models.PROTECT,
        verbose_name='Комплектующее',
    )
    quantity = models.PositiveIntegerField(verbose_name='Количество')
    price = models.FloatField(verbose_name='Цена за единицу')

    class Meta:
        verbose_name = 'Позиция заказа'
        verbose_name_plural = 'Позиции заказа'

    def __str__(self) -> str:
        return f'{self.product.name} x{self.quantity}'

    @property
    def sum_price(self) -> float:
        return self.price * self.quantity
