from django.urls import path, include
from . import views
from django.contrib.auth import views as auth_views 

app_name = 'blogs'

urlpatterns = [
    # 主页：显示所有博文
    path('', views.index, name='index'),
    # 博客列表页
    path('blogs/', views.blogs, name='blogs'),
    # 单个博客详情
    path('blogs/<int:blog_id>/', views.blog, name='blog'),
    # 创建博客
    path('new_blog/', views.new_blog, name='new_blog'),
    # 发布新博文
    path('new_post/<int:blog_id>/', views.new_post, name='new_post'),
    # 编辑博文
    path('edit_post/<int:post_id>/', views.edit_post, name='edit_post'),

    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='blogs/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='blogs:index'), name='logout'),
]