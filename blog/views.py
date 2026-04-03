from django.shortcuts import render, redirect
from blog.models import Category, Post
# Create your views here.
def homepage(request):
    all_posts = Post.objects.all()

    context = {
        'posts': all_posts
    }
    return render(request, "index.html", context)

def addpage(request):

    if request.method == "POST":
        body = request.POST

        new_title = body.get('title')
        new_category = body.get('category')
        new_content = body.get('content')
        new_created_at = body.get('created_at')

        new_post = Post(
            title = new_title,
            category_id = new_category,
            content = new_content,
            created_at = new_created_at
        )
        new_post.save()
        return redirect("/")

    return render(request, "add.html")

def viewpage(request, post_id):
    selected_post = Post.objects.get(id=post_id)

    context = {
        "post": selected_post
    }

    return render(request, "view.html", context)

def categorypage(request, category_name):
    selected_category = Post.objects.filter(category=category_name)

    context = {
        "post": selected_category
    }

    return render(request, "category.html", context)

