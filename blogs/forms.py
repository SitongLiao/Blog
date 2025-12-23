from django import forms
from .models import Blog, BlogPost

class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ['title', 'description']
        labels = {'title': '博客标题', 'description': '博客描述'}

class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ['title', 'content']
        labels = {'title': '文章标题', 'content': '文章内容'}
        widgets = {'content': forms.Textarea(attrs={'cols': 80})}