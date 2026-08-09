from bot.models import Plato




def buscar_platos(categoria = None, precio_max = None, vegetariano = None, vegano = None, sin_gluten = None, picante = None):

    #print("categoria:", categoria)
   # print("precio_max:", precio_max)
    #print("vegetariano:", vegetariano)
    #print("vegano:", vegano)
    #print("sin_gluten:", sin_gluten)
   # print("picante:", picante)

    platos = Plato.objects.all()

    if categoria:
        platos = platos.filter(categoria = categoria)

    if precio_max is not None:
        platos = platos.filter(precio__lte = precio_max)

    if vegetariano is not None:
        platos = platos.filter(vegetariano = vegetariano)

    if vegano is not None:
        platos = platos.filter(vegano = vegano)

    if sin_gluten is not None:
        platos = platos.filter(sin_gluten = sin_gluten)

    if picante is not None:
        platos = platos.filter(picante = picante)

    resultado = []

    for plato in platos:

        resultado.append(
            {
                "nombre": plato.nombre,
                "descripcion": plato.descripcion,
                "precio": float(plato.precio),
                "calorias": plato.calorias,
                "ingredientes": plato.ingredientes,
            }
        )
    
    return resultado


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "buscar_platos",
            "description": "Busca platos del restaurante aplicando filtros.",
            "parameters": {
                "type": "object",
                "properties": {
                    "categoria": {
                        "type": "string",
                        "description": "ENT, PRI, POS o BEB"
                    },
                    "precio_max": {
                        "type": "number",
                        "description": "Solo incluir este parámetro si el usuario ha dicho explícitamente que quiere o no un plato vegetariano."
                    },
                    "vegetariano": {
                        "type": "boolean",
                        
                    },
                    "vegano": {
                        "type": "boolean",
                        "description": "Solo incluir este parámetro si el usuario lo ha indicado explícitamente."
                    },
                    "sin_gluten": {
                        "type": "boolean",
                        "description": "Solo incluir este parámetro si el usuario lo ha indicado explícitamente."
                    },
                    "picante": {
                        "type": "boolean",
                        "description": "Solo incluir este parámetro si el usuario lo ha indicado explícitamente."
                    }
                }
            }
        }
    }
]