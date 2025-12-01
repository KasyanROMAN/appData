from django.shortcuts import render
from store.models import Category
from store.models import Product

# Create your views here.


# get_id = Category.objects.get(id = 1)
# print(get_id.name, get_id.price)

# products = Product.objects.all() 
# for product in products: 
#     print(product.id, product.name, product.price)
category = Category.objects.create(name="Смартфони", slug="smartphones")

category = Category.objects.all()
for i in category:
    print(i.name)