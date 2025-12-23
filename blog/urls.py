from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('blogs.urls')),  # 包含应用URL
    path('accounts/', include('django.contrib.auth.urls')),  # 内置认证URL
]