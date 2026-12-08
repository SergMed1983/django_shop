from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название")
    # Добавлен default="", чтобы Django не спрашивал значение при миграции
    slug = models.SlugField(max_length=200, unique=True, default="", verbose_name="URL-идентификатор")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class Product(models.Model):
    # null=True, blank=True нужны, чтобы при создании товара можно было не выбирать категорию
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', null=True, blank=True,
                                 verbose_name="Категория")

    name = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(blank=True, verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Изображение")
    created_at = models.DateTimeField(auto_now_add=True)

      return self.name


class Meta:
    verbose_name = "Товар"
        verbose_name_plural = "Товары"
