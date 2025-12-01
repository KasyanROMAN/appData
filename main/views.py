from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from main.models import Person
from django.db.models import Avg, Min, Max, Sum
from django.http import HttpResponseRedirect
from django.core.cache import cache
from main.tasks import send_email
# # Create your views here.


# # def Pr(request):
# #     return HttpResponse('Hello World!!!')

# # def Privet(request, num1, num2):
# #     return HttpResponse(num1 +num2)

# # def Lev5(request):
# #     return HttpResponse('My name is Lev')

# # def Bnb(request):
# #     a = {1:321, 2:754, 3:789}
# #     return JsonResponse(a)

# # def Llll(request):
# #     return render(request, 'index.html')

# # def Llll2(request):
# #     return render(request, 'index2.html')


# # def Plk(request):
# #     a = {
# #         'name':'Lev',
# #         'age':13
# #     }
# #     return render(request, 'index.html', a)


# # def index(request):
# #     header = "Данные пользователя" # обычная переменная
# #     langs = ["Python", "Java", "C#"] # список
# #     user ={"name" : "Tom", "age" : 23} # словарь
# #     address = ("Абрикосовая", 23, 45) # кортеж
    
# #     data = {"header": header, "langs": langs, "user": user, "address": address}
# #     return render(request, "index.html", context=data)


# # def kjkj(request):
# #     b = {
# #         'Hello':14
# #     }
# #     return render(request, 'index.html', b)


# from django.shortcuts import render


# def get(request):
#     context = {
#         "tehnika": [
#             {
#                 "image": "deps/images/goods/set of tea table and three chairs.jpg",
#                 "name": "Чайный столик и три стула",
#                 "description": "Комплект из трёх стульев и дизайнерский столик для гостинной комнаты.",
#                 "price": 150.00,
#             },
#             {
#                 "image": "deps/images/goods/set of tea table and two chairs.jpg",
#                 "name": "Чайный столик и два стула",
#                 "description": "Набор из стола и двух стульев в минималистическом стиле.",
#                 "price": 93.00,
#             },
#             {
#                 "image": "deps/images/goods/double bed.jpg",
#                 "name": "Двухспальная кровать",
#                 "description": "Кровать двухспальная с надголовником и вообще очень ортопедичная.",
#                 "price": 670.00,
#             },
#             {
#                 "image": "deps/images/goods/kitchen table.jpg",
#                 "name": "Кухонный стол с раковиной",
#                 "description": "Кухонный стол для обеда с встроенной раковиной и стульями.",
#                 "price": 365.00,
#             },
#             {
#                 "image": "deps/images/goods/kitchen table 2.jpg",
#                 "name": "Кухонный стол с встройкой",
#                 "description": "Кухонный стол со встроенной плитой и раковиной. Много полок и вообще красивый.",
#                 "price": 430.00,
#             },
#             {
#                 "image": "deps/images/goods/corner sofa.jpg",
#                 "name": "Угловой диван для гостинной",
#                 "description": "Угловой диван, раскладывается в двухспальную кровать, для гостинной и приема гостей самое то!",
#                 "price": 610.00,
#             },
#             {
#                 "image": "deps/images/goods/bedside table.jpg",
#                 "name": "Прикроватный столик",
#                 "description": "Прикроватный столик с двумя выдвижными ящиками (цветок не входит в комплект).",
#                 "price": 55.00,
#             },
#             {
#                 "image": "deps/images/goods/sofa.jpg",
#                 "name": "Диван обыкновенный",
#                 "description": "Диван, он же софа обыкновенная, ничего примечательного для описания.",
#                 "price": 190.00,
#             },
#             {
#                 "image": "deps/images/goods/office chair.jpg",
#                 "name": "Стул офисный",
#                 "description": "Описание товара, про то какой он классный, но это стул, что тут сказать...",
#                 "price": 30.00,
#             },
#             {
#                 "image": "deps/images/goods/plants.jpg",
#                 "name": "Растение",
#                 "description": "Растение для украшения вашего интерьера подарит свежесть и безмятежность обстановке.",
#                 "price": 10.00,
#             },
#             {
#                 "image": "deps/images/goods/flower.jpg",
#                 "name": "Цветок стилизированный",
#                 "description": "Дизайнерский цветок (возможно искусственный) для украшения интерьера.",
#                 "price": 15.00,
#             },
#             {
#                 "image": "deps/images/goods/strange table.jpg",
#                 "name": "Прикроватный столик",
#                 "description": "Столик, довольно странный на вид, но подходит для размещения рядом с кроватью.",
#                 "price": 25.00,
#             },
#         ],
#     }
#     return render(request, "index2.html", context)


# def Pr(request):
#     return render(request, 'index.html')


# def index(request):
#     return render(request, 'index.html')

# def index2(request):
#     name = request.POST.get('name', 'non')
#     age = request.POST.get('age', 0)
#     return HttpResponse(f'Hello {name}-{age}')


from django.core.cache import cache

def index(request):
    send_email.delay()
    
    cache_key = 'all'
    person = cache.get(cache_key)  # сразу присваиваем

    if not person:
        person = Person.objects.all()
        cache.set(cache_key, person, timeout=60*60)

    context = {
        'person': person
    }

    return render(request, 'index.html', context)


def addUser(request):
    if request.method == 'POST':
        newPerson = Person()
        newPerson.name = request.POST.get('name')
        newPerson.age = request.POST.get('age')
        newPerson.save()
        return HttpResponseRedirect('/')
    else:
        return render(request, 'index2.html')


def full_age(request):
    person = Person.objects.filter(age__gt = 18)
    fullAgee = {
        'full':person
    }
    return render(request, 'fullage.html', fullAgee)



def del_user(request, id):
    try:
        person = Person.objects.get(id = id)
        person.delete()
        return HttpResponseRedirect('/')
    except Person.DoesNotExist:
        return HttpResponse('Not Found')

    
def update_user(request, id):
    try:
        person = Person.objects.get(id = id)
        if request.method == 'POST':
            person.name = request.POST.get('name')
            person.age = request.POST.get('age')
            person.save()
            return HttpResponseRedirect('/')
        else:
            return render(request, 'update.html', {'person':person})
    except Person.DoesNotExist:
        return HttpResponse('Користувача немає')


def detail(request, id):
    try:
        person = Person.objects.get(id = id)
        detail1 = {
            'person':person
        }
        return render(request, 'detail.html', detail1)
    except Person.DoesNotExist:
        return HttpResponse('Користувача немає')

        

