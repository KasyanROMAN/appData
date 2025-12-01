from django.contrib import admin
from car.models import Car

# admin.site.register(Car)
@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('model', 'description', 'price', 'brand', 'created_at', 'updated_at', 'is_active', )
    ordering = ('-price',)
    search_fields = ('description',)
    list_per_page = 2
    fields = ('price', 'brand', 'is_active', 'model', 'description','image',)
    save_on_top = True
    list_display_links = ('description', 'model',)