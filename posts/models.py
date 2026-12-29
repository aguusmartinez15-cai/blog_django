from django.db import models


class Post(models.Model):
    # Opciones posibles para el estado del post
    ESTADOS = [
        ("borrador", "Borrador"),
        ("publicado", "Publicado"),
        ("archivado", "Archivado"),
    ]

    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    autor = models.CharField(max_length=100)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default="borrador")
    imagen = models.ImageField(upload_to="posts/", null=True, blank=True)

    class Meta:
        # Ordena los posts del más nuevo al más viejo
        ordering = ["-fecha_creacion"]

    def __str__(self):
        # Muestra el título del post en el admin
        return self.titulo
    