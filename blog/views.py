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
    categories = Category.objects.all()

    if request.method == "POST":
        new_title = request.POST.get('title')
        new_category = request.POST.get('category')
        new_content = request.POST.get('content')
        new_created_at = request.POST.get('created_at')

        print("CATEGORY VALUE:", new_category) 

        new_post = Post(
            title=new_title,
            category_id=new_category,   
            content=new_content,
            created_at=new_created_at
        )
        new_post.save()

        return redirect("/")

    

    return render(request, "add.html", {"categories": categories})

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

def deletepage(request, post_id):
    selected_post = Post.objects.get(pk=post_id)
    if request.method == "POST":
      selected_post.delete()
     
      return redirect('/')

    context = {
        "post": selected_post
    }
    return render (request, "delete.html", context)

def editpage(request, post_id):
    post = Post.objects.get(id=post_id)
    categories = Category.objects.all()  

    if request.method == "POST":
        post.title = request.POST.get('title')
        post.category_id = request.POST.get('category') 
        post.content = request.POST.get('content')
        post.created_at = request.POST.get('created_at')

        post.save()
        return redirect("/")

    return render(request, "edit.html", {
        "post": post,
        "categories": categories   
    })