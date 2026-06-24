from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('register/', views.register_view),
    path('login/', views.login_view),
    path('logout/', views.logout_view),

    path('add/', views.add_post, name='add_post'),
    path('like/<int:post_id>/', views.like_post),

    path('post/<int:post_id>/', views.post_detail, name='post_detail'),
    path('post/<int:post_id>/comment/', views.add_comment),

    path('profile/', views.profile),
    path('dashboard/', views.dashboard),
]