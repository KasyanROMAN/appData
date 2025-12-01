from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length = 20, unique = True, verbose_name = 'Ім`я Категорії')
    slug = models.SlugField(max_length = 50, unique = True, verbose_name = 'Slug')
class Product(models.Model):
    name = models.CharField(max_length = 20, blank = False, verbose_name = 'Ім`я Продукта')
    description = models.TextField(blank = True, verbose_name = 'Опис')
    price = models.DecimalField(max_digits = 6, decimal_places = 3, verbose_name = 'Ціна')
    category = models.ForeignKey(Category, on_delete = models.CASCADE)
