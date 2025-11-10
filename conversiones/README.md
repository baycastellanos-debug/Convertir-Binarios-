# Proyecto Conversor de Binario Desarrollo de App en Python Django

Este es un simple proyecto en Django que convierte un número binario (ingresado por el usuario) a sus equivalentes en Decimal, Octal y Hexadecimal.

## Características

* Formulario de entrada con validación (solo acepta '0' y '1').
* Conversión en tiempo real a Decimal, Octal y Hexadecimal.
* Interfaz de usuario futurista (modo oscuro).
* Mensajes de error si la entrada no es binaria.

## Tecnologías Utilizadas

* Python 3
* Django

## Cómo ejecutar la aplicación

Sigue estos pasos para levantar el proyecto en tu máquina local:

1.  **Descarga los archivos** o clona el repositorio.

2.  **Abre una terminal** en la carpeta del proyecto (donde está `manage.py`).

3.  **Instala Django** (si no lo tienes):
    ```bash
    pip install django
    ```

4.  **Aplica las migraciones** de la base de datos:
    ```bash
    python manage.py migrate
    ```

5.  **¡Arranca el servidor!**
    ```bash
    python manage.py runserver
    ```

6.  **Abre tu navegador** y visita la siguiente dirección:
    ```
    [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
    ```