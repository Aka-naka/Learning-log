from django.shortcuts import render
from .models import Post

# Create your views here.
def post__list(request):
    #retriebve posts
    posts = Post.objects.all()
    #send to a template
    return render(request, "blog.html", {"posts" : posts})
    #return a response

from django.http import HttpResponse

def blog(request):
    return render(request, 'blog/blog.html', {blo})

def post_detail(request, id):
    return HttpResponse("Hello, welcome to my post!")