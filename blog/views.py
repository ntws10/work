from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Post, Comment, Like, Category


def home(request):
    q = request.GET.get('q')
    posts = Post.objects.all().order_by('-created_at')

    if q:
        posts = posts.filter(title__icontains=q)

    return render(request, 'index.html', {
        'posts': posts,
        'categories': Category.objects.all()
    })


# REGISTER
def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username band'})

        User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'register.html')


# LOGIN
def login_view(request):
    if request.method == 'POST':
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('home')

        return render(request, 'login.html', {'error': 'Xato login'})

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


# ADD POST
@login_required
def add_post(request):
    if request.method == 'POST':
        Post.objects.create(
            user=request.user,
            title=request.POST['title'],
            body=request.POST['body']
        )
        return redirect('home')

    return render(request, 'addpost.html')


# LIKE
@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    like, created = Like.objects.get_or_create(user=request.user, post=post)

    if not created:
        like.delete()

    return redirect('home')


# POST DETAIL + VIEWS
def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    post.views += 1
    post.save()

    comments = Comment.objects.filter(post=post)

    return render(request, 'post_detail.html', {
        'post': post,
        'comments': comments
    })


# COMMENT
@login_required
def add_comment(request, post_id):
    if request.method == 'POST':
        Comment.objects.create(
            user=request.user,
            post_id=post_id,
            body=request.POST['body']
        )
    return redirect('post_detail', post_id=post_id)


# PROFILE
@login_required
def profile(request):
    posts = Post.objects.filter(user=request.user)
    return render(request, 'profile.html', {'posts': posts})


# DASHBOARD
@login_required
def dashboard(request):
    return render(request, 'dashboard.html', {
        "users": User.objects.count(),
        "posts": Post.objects.count(),
        "comments": Comment.objects.count(),
        "likes": Like.objects.count(),
    })