from django.db import models

# Create your models here.
class Car(models.Model):
    model = models.CharField(max_length = 100, verbose_name = 'Назва Машини')
    description = models.TextField(blank = True, verbose_name = 'Опис')
    price = models.DecimalField(max_digits = 10, decimal_places = 3, verbose_name = 'Ціна')
    brand = models.CharField(max_length = 20, blank = False, verbose_name = 'Марка Автомобіля')
    image = models.ImageField(upload_to = 'car/', blank = True, null = True)
    created_at = models.DateTimeField(auto_now_add = True, verbose_name = 'Дата Створення')
    updated_at = models.DateTimeField(auto_now = True, verbose_name = 'Дата Оновлення')
    is_active = models.BooleanField(default = True, verbose_name = 'Наявність')
    class Meta: 
        verbose_name = "Машина" 
        verbose_name_plural = "Машини" 

    def __str__(self):
        return self.model