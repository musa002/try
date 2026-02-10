from django.shortcuts import render
from .models import Post	

# Create your views here.
def index(request):
	return render(request, 'book/index.html')

def posts(request):
	posts = Post.objects.order_by('date_added')
	context = {'posts': posts}
	return render(request, 'book/post.html', context)
