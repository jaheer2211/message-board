"""
from django.shortcuts import render
from .models import Post
# Create your views here.
"""
"""
def post_list(request):
    Posts=Post.objects.all()
    return render(request,"post_list.html",{"posts":Posts})
"""

from django.views.generic import ListView
from .models import Post

class PostList(ListView):
    model =Post
    template_name = "post_list.html"