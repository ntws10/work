from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Post, Comment

def home(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'index.html', {'posts': posts})

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        if User.objects.filter(username=username).exists():
            return render(request, 'auth/register.html', {'error': 'Bu foydalanuvchi nomi band!'})
        User.objects.create_user(username=username, password=password)
        return redirect('login')
    return render(request, 'auth/register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'auth/login.html', {'error': 'Xato foydalanuvchi nomi yoki parol!'})
    return render(request, 'auth/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def add_post_view(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        body = request.POST.get('body')
        Post.objects.create(user=request.user, title=title, body=body)
        return redirect('home')
    return render(request, 'addpost.html')

@login_required(login_url='login')
def add_comment_view(request, post_id):
    if request.method == 'POST':
        post = get_object_or_404(Post, id=post_id)
        body = request.POST.get('body')
        if body:
            Comment.objects.create(post=post, user=request.user, body=body)
    return redirect('home')

@login_required(login_url='login')
def delete_post_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if post.user == request.user:
        post.delete()
    return redirect(request.META.get('HTTP_REFERER', 'home'))

@login_required(login_url='login')
def delete_comment_view(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    if comment.user == request.user:
        comment.delete()
    return redirect(request.META.get('HTTP_REFERER', 'home'))

@login_required(login_url='login')
def profile_view(request):
    my_posts = Post.objects.filter(user=request.user).order_by('-created_at')
    my_comments = Comment.objects.filter(user=request.user).order_by('-created_at')
    context = {
        'my_posts': my_posts,
        'my_comments': my_comments
    }
    return render(request, 'profile.html', context)