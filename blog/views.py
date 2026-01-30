from django.shortcuts import render, get_object_or_404
from .models import blog
# Create your views here.
def monblog (request):
  blogs = blog.objects.order_by('-date')#[:5]
  return render (request, 'blog/monblog.html',{'blogs':blogs})

def detail (request, blog_id):
  blogd = get_object_or_404(blog, pk=blog_id)
  return render (request, 'blog/detail.html',{'blog':blogd} )