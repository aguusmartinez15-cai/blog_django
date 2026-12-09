# Blog Django

Proyecto base de un blog web desarrollado con Django.

## Descripción

Este repositorio contiene la estructura inicial de un proyecto Django para construir un blog. Incluye la configuración base del proyecto (`blog_project`) y una aplicación llamada `posts`. El idioma está configurado en español (`es-ar`) y la zona horaria es `America/Argentina/Buenos_Aires`.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/aguusmartinez15-cai/blog_django.git
```

Entrar a la carpeta del proyecto:

```bash
cd blog_django
```

Crear el entorno virtual:

```bash
python -m venv venv
```

Activar el entorno virtual.

En Windows PowerShell:

```bash
.\venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source venv/bin/activate
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

Ejecutar el servidor:

```bash
python manage.py runserver
```

Abrir en el navegador: http://127.0.0.1:8000/

## Aplicaciones

- **posts**: aplicación inicial para manejar las publicaciones del blog.
## Base de datos y panel admin

El blog usa un modelo `Post` guardado en SQLite. Cada post tiene título, contenido, autor, fecha de creación y estado (borrador, publicado o archivado).

### Cómo preparar la base de datos

```
python manage.py makemigrations
python manage.py migrate
```

### Cómo entrar al panel admin

1. Crear un superusuario:
2. Prender el servidor:
3. Entrar a `http://127.0.0.1:8000/admin/` con el usuario y la contraseña creados.
4. Desde **Posts** se pueden crear, editar y borrar publicaciones.

En la página de inicio y en `/posts/` solo se muestran los posts con estado **Publicado**.
