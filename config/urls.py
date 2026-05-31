from django.contrib import admin
from django.urls import path
from blog import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('posts/add/', views.add_post_view, name='add_post'),
    path('posts/<int:post_id>/comment/', views.add_comment_view, name='add_comment'),
    path('posts/<int:post_id>/delete/', views.delete_post_view, name='delete_post'),
    path('comments/<int:comment_id>/delete/', views.delete_comment_view, name='delete_comment'),
    path('profile/', views.profile_view, name='profile'),
]
