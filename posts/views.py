from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from .forms import PostForm


# Página de inicio: muestra los últimos posts publicados
def inicio(request):
    posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")
    return render(request, "posts/inicio.html", {"posts": posts})


# Página Acerca de
def acerca(request):
    return render(request, "posts/acerca.html")


# READ: listado de todos los posts
def lista_posts(request):
    posts = Post.objects.all().order_by("-fecha_creacion")
    return render(request, "posts/lista_posts.html", {"posts": posts})


# READ: detalle de un post
def detalle_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, "posts/detalle_post.html", {"post": post})


# CREATE: crear un post nuevo
def crear_post(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save()
            return redirect("detalle_post", pk=post.pk)
    else:
        form = PostForm()
    return render(request, "posts/post_form.html", {"form": form, "titulo_pagina": "Crear post"})


# UPDATE: editar un post existente
def editar_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect("detalle_post", pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, "posts/post_form.html", {"form": form, "titulo_pagina": "Editar post"})


# DELETE: eliminar un post (con confirmación)
def eliminar_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        post.delete()
        return redirect("lista_posts")
    return render(request, "posts/post_confirm_delete.html", {"post": post})
