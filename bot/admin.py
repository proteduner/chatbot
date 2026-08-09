from django.contrib import admin
from .models import Plato
from django.utils.html import format_html

@admin.register(Plato)
class PlatoAdmin(admin.ModelAdmin):
    
    #los campos de los platos que se mostraran en el listado
   
    list_display = ['miniatura','nombre', 'descripcion','categoria', 'precio','calorias', 'sin_gluten']
    
    
    readonly_fields = ("miniatura",)

    def miniatura(self, obj):
        
        if obj.imagen:
            
            return format_html('<img src="{}" width="120" style="border-radius:8px;" />', obj.imagen.url)
        
        return "Sin imagen"

    miniatura.short_description = "Imagen"
    
    
    #busqueda por filtrado
   
    list_filters = ['nombre', 'categoria']
    
    #barra busquedaS
    
    search_fields = ['nombre', 'descripcion']