from django.contrib import admin
from django.urls import path, include
from main import views
urlpatterns = [
    # path('Lev1/', views.Pr),
    # path('Qwe2/<int:num1>/<int:num2>/', views.Privet),
    # path('Mnb/Lkj/', views.Lev5),
    # path('Poj/', views.Bnb),
    # path('Bvvb', views.Llll),
    # path('Uyuy', views.Llll2),
    # path('ghgh', views.Plk),
    # path('Mnbmnb', views.index),
    # path('Lev12', views.kjkj),
    # path('Lev44', views.get),
    # path('Lev777/', views.Pr),
    path('', views.index, name = 'index'),
    # path('Lev123/', views.index2, name = 'index2'),
    path('addUser/', views.addUser, name = 'adduser'),
    path('fullage/', views.full_age, name = 'fullage'),
    path('delUser/<int:id>', views.del_user, name = 'delUser'),
    path('updateUser/<int:id>', views.update_user, name = 'updateUser'),
    path('detail/<int:id>', views.detail, name = 'detail')

]