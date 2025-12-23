from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Blog, BlogPost

# 注册模型
admin.site.register(Blog)
admin.site.register(BlogPost)