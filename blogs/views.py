from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from .models import Blog, BlogPost
from .forms import BlogForm, BlogPostForm

# 主页：显示所有博文（所有博客的博文都显示，这是正常的）
def index(request):
    # 字段名改为date_published
    posts = BlogPost.objects.all().order_by('-date_published')
    context = {'posts': posts}
    return render(request, 'blogs/index.html', context)

# 博客列表页：显示所有博客
def blogs(request):
    blogs = Blog.objects.all().order_by('-date_created')
    context = {'blogs': blogs}
    return render(request, 'blogs/blogs.html', context)

# 单个博客详情页：只显示当前博客的博文（核心逻辑）
def blog(request, blog_id):
    # 1. 获取当前点击的博客（比如ID=2的“技术博客”）
    blog = get_object_or_404(Blog, id=blog_id)
    # 2. 只查询当前博客关联的博文（关键：blog.blogpost_set）
    # 字段名改为date_published
    posts = blog.blogpost_set.order_by('-date_published')
    context = {'blog': blog, 'posts': posts}
    return render(request, 'blogs/blog.html', context)

# 创建博客（需登录）
@login_required
def new_blog(request):
    if request.method != 'POST':
        form = BlogForm()
    else:
        form = BlogForm(request.POST)
        if form.is_valid():
            new_blog = form.save(commit=False)
            new_blog.owner = request.user
            new_blog.save()
            return redirect('blogs:blogs')
    
    context = {'form': form}
    return render(request, 'blogs/new_blog.html', context)

# 发布新博文（需登录，且博文自动关联到当前博客）
@login_required
def new_post(request, blog_id):
    # 获取当前要发布博文的博客（比如ID=2的“技术博客”）
    blog = get_object_or_404(Blog, id=blog_id)
    
    if request.method != 'POST':
        form = BlogPostForm()
    else:
        form = BlogPostForm(request.POST)
        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.blog = blog  # 核心：把博文关联到当前博客
            new_post.owner = request.user
            new_post.save()
            # 发布后返回当前博客的详情页
            return redirect('blogs:blog', blog_id=blog_id)
    
    context = {'blog': blog, 'form': form}
    return render(request, 'blogs/new_post.html', context)

# 编辑博文（需登录且只能编辑自己的）
@login_required
def edit_post(request, post_id):
    post = get_object_or_404(BlogPost, id=post_id)
    blog = post.blog
    
    # 验证所有权
    if post.owner != request.user:
        raise PermissionDenied
    
    if request.method != 'POST':
        form = BlogPostForm(instance=post)
    else:
        form = BlogPostForm(instance=post, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('blogs:blog', blog_id=blog.id)
    
    context = {'post': post, 'blog': blog, 'form': form}
    return render(request, 'blogs/edit_post.html', context)

# 用户注册视图
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
def register(request):
    """用户注册"""
    if request.method != 'POST':
        form = UserCreationForm()
    else:
        form = UserCreationForm(data=request.POST)
        if form.is_valid():
            new_user = form.save()
            login(request, new_user)  # 注册后自动登录
            return redirect('blogs:index')
    
    context = {'form': form}
    return render(request, 'registration/register.html', context)