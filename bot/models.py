from django.db import models


class Plato(models.Model):

    class Categoria(models.TextChoices):
        ENTRANTE = "ENT", "Entrante"
        PRINCIPAL = "PRI", "Principal"
        POSTRE = "POS", "Postre"
        BEBIDA = "BEB", "Bebida"

    nombre = models.CharField(max_length = 100)
    descripcion = models.TextField()

    categoria = models.CharField(
        max_length = 3,
        choices = Categoria.choices
    )

    precio = models.DecimalField(max_digits= 5, decimal_places = 2)

    calorias = models.PositiveIntegerField()

    vegetariano = models.BooleanField(default = False)
    vegano = models.BooleanField(default = False)
    
    sin_gluten = models.BooleanField(default = False)
    picante = models.BooleanField(default = False)

    ingredientes = models.TextField()

    imagen = models.ImageField(upload_to="platos/", blank = True, null = True)

    def __str__(self):
        return self.nombre