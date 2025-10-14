from django.contrib import admin
from .models import Producto, CarritoItem  # Importa los modelos correctos

# Configuración del admin para Producto
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion', 'precio')

# Configuración del admin para CarritoItem
class CarritoItemAdmin(admin.ModelAdmin):
    list_display = ('producto', 'cantidad', 'subtotal_display')

    def subtotal_display(self, obj):
        return obj.subtotal()
    subtotal_display.short_description = 'Subtotal'

# Registrar modelos en el admin
admin.site.register(Producto, ProductoAdmin)
admin.site.register(CarritoItem, CarritoItemAdmin)

