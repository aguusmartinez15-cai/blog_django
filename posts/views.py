from django.shortcuts import render
from .models import Post


# Vista de la página de inicio (muestra los últimos posts publicados)
def inicio(request):
    posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")
    return render(request, "posts/inicio.html", {"posts": posts})


# Vista de la página Acerca de
def acerca(request):
    return render(request, "posts/acerca.html")


# Vista del listado de posts publicados
def lista_posts(request):
    posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")
    context = {
        "posts": posts,
    }
    return render(request, "posts/lista_posts.html", context)
