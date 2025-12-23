from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Blog(models.Model):
    """博客模型（可理解为“博客专栏”）"""
    title = models.CharField(max_length=200)  # 博客标题
    description = models.TextField(blank=True)  # 博客描述（可选）
    owner = models.ForeignKey(User, on_delete=models.CASCADE)  # 关联创建者
    date_created = models.DateTimeField(auto_now_add=True)  # 创建时间

    def __str__(self):
        return self.title  # 显示标题


class BlogPost(models.Model):
    """博文模型"""
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE) # 关联所属博客
    title = models.CharField(max_length=200)  # 博文标题
    content = models.TextField()  # 博文内容
    owner = models.ForeignKey(User, on_delete=models.CASCADE)  # 关联作者
    date_published = models.DateTimeField(default=timezone.now)  # 发布时间
    date_updated = models.DateTimeField(auto_now=True)  # 最后更新时间

    class Meta:
        ordering = ['-date_published']  # 默认按发布时间倒序排列（最新的在前）

    def __str__(self):
        return f"{self.title} ({self.date_published.strftime('%Y-%m-%d')})"