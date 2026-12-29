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
## CRUD de posts con imágenes (Preentrega 10)

### Cómo ejecutar el proyecto

```
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Después entrar a `http://127.0.0.1:8000/`.

### Operaciones CRUD disponibles

| Operación | URL |
|---|---|
| Listar posts | `/posts/` |
| Ver detalle | `/posts/<id>/` |
| Crear post | `/posts/crear/` |
| Editar post | `/posts/<id>/editar/` |
| Eliminar post (con confirmación) | `/posts/<id>/eliminar/` |

### Manejo de imágenes

- El modelo `Post` tiene un campo opcional `imagen = models.ImageField(upload_to="posts/", null=True, blank=True)`.
- En `settings.py` se configuró `MEDIA_URL = "/media/"` y `MEDIA_ROOT = BASE_DIR / "media"`.
- En `blog_project/urls.py` se agregó `static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)` para ver las imágenes en desarrollo.
- El formulario `PostForm` (en `posts/forms.py`) es un `ModelForm` y las vistas de crear y editar reciben `request.FILES`.
- El template `post_form.html` usa `enctype="multipart/form-data"` para poder enviar la imagen.
- Las imágenes se guardan en la carpeta `media/posts/`, que no se sube al repositorio.

### Dependencia nueva

- **Pillow**: necesaria para usar `ImageField`. Ya está incluida en `requirements.txt`.
- También se fijó **Django 5.2.20** (versión LTS) para que el proyecto se instale sin problemas.

### Cómo probar la carga de imágenes

1. Entrar a `/posts/crear/`.
2. Completar el formulario y elegir una imagen con **"Elegir archivo"**.
3. Guardar: se abre el detalle del post con la imagen.
4. Probar también crear un post sin imagen, editar uno cambiándole la foto y eliminar uno.
