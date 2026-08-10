# Chatbot recomendador de platos

<img width="1848" height="976" alt="Captura desde 2026-08-08 10-45-29" src="https://github.com/user-attachments/assets/7c6b1ae7-eef1-4f46-b320-02ae540f8950" />

El presente proyecto se centra en un chatbot que recomienda platos a los usuarios en función de sus necesidades. Entre ellas se encuentran el presupuesto máximo, las restricciones alimentarias y el grado de saciedad.


## Funcionamiento


El funcionamiento es simple, en primer lugar el asistente le pregunta al usuario en qué puede ayudarle. Si la respuesta del usuario resulta de carácter indeciso, el asistente le preguntará por todos los aspectos ya comentados previamente. 

<img width="366" height="511" alt="Captura desde 2026-08-08 10-58-54" src="https://github.com/user-attachments/assets/8c0f70c1-0016-4f3a-8e8c-b5c300a1a5d2" />




Con la información recopilada del usuario, el asistente procederá a consultar en la base de datos de la aplicación las opciones que cumplan con los criterios indicados por éste.

<img width="366" height="511" alt="Captura desde 2026-08-08 11-00-25" src="https://github.com/user-attachments/assets/4e41eb09-1b64-48bf-8546-1d92048dfa3f" />
<br>

<img width="366" height="511" alt="Captura desde 2026-08-08 11-00-52" src="https://github.com/user-attachments/assets/2a3d876e-eb1a-470c-b1ee-4c5f24512a46" />

<br>



<img width="366" height="511" alt="Captura desde 2026-08-08 11-01-10" src="https://github.com/user-attachments/assets/bcb47f06-22ee-4669-81d2-8375a6ef5333" />



El usuario podrá echarle un vistazo a las recomendaciones recibidas, seguir interactuando con el asistente en caso de necesitar más información al respecto o barajar otras posibilidades.

<img width="1802" height="671" alt="Captura desde 2026-08-08 11-01-31" src="https://github.com/user-attachments/assets/cc60f570-5b43-4616-86b4-160d2f4fc4bb" />

<br>
<br>
<img width="1776" height="516" alt="Captura desde 2026-08-08 11-01-51" src="https://github.com/user-attachments/assets/917f8da5-ae1a-47c0-935b-9c41f4db6dfe" />

<br>

## Requisitos

Para probarlo se necesita:

1. Tener Python y Git instalados.
2. Instalar y configurar Ollama.
3. Abrir una terminal y clonar el respositorio.
4. Situarnos dentro de repositorio mediante el comando cd desde una terminal.
5. Crear un entorno virtual mediante el comando "python -m venv venv". (En linux si no funciona poniendo solo python probar con python3 para cualquier comando que quiera ejecutarse con este lenguaje.
6. Activar el entorno:
   - Windows: venv\Scripts\activate
   - Linux: source venv/bin/activate
7. Instalar todas las dependencias alojadas en el archivo requirements.txt mediante el comando "pip install -r requirements.txt".
8. Realizar las migraciones de la base de datos con "python manage.py migrate".
9. Cargar los datos de prueba ejecutando "python manage.py loaddata db.json".
10. Poner en marcha el servidor con el comando "python manage.py runserver".

Ya con éste último paso podremos acceder a la aplicación web con el chatbot en localhost. Para pararlo solo deberemos hacer Ctrl + c desde la terminal en la que arrancamos el servidor.



## Tecnologías utilizadas

- Python
- Django
- SQLite
- Ollama
- Modelo LLM local
- HTMX
- HTML / CSS
- JavaScript














