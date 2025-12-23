Blog程序设计
一个基于 Django 框架开发的轻量级博客系统，支持用户认证、博客管理、博文发布 / 编辑等核心功能，采用 MVT 架构实现代码解耦，适配基础的个人博客使用场景。

环境准备：
1.创建并激活虚拟环境
python -m venv venv
venv\Scripts\activate

2.安装依赖
pip install django==6.0

运行项目：
1.数据库迁移：
python manage.py makemigrations blogs
python manage.py migrate

2.创建超级用户（用于后台管理）
python manage.py createsuperuser

3.启动开发服务器
python manage.py runserver

4.访问项目
前台：http://127.0.0.1:8000
后台管理：http://127.0.0.1:8000/admin

项目结构：
BLOG_PROJECT/
├── blog/                     # 项目核心配置目录
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py           # 项目全局配置（应用注册、静态文件、认证等）
│   ├── urls.py               # 项目根URL路由配置
│   └── wsgi.py
├── blogs/                    # 博客功能应用目录
│   ├── __init__.py
│   ├── admin.py              # 后台管理注册
│   ├── apps.py               # 应用配置
│   ├── forms.py              # 表单定义（博客、博文）
│   ├── models.py             # 数据模型（Blog、BlogPost）
│   ├── tests.py              # 测试文件
│   ├── urls.py               # 应用内URL路由配置
│   ├── views.py              # 视图函数（页面逻辑）
│   ├── migrations/           # 数据库迁移文件
│   ├── static/               # 静态资源目录
│   │   └── blogs/
│   │       └── css/
│   │           └── style.css  # 页面样式文件
│   └── templates/            # 前端模板目录
│       └── blogs/
│           ├── base.html     # 基础模板（所有页面继承）
│           ├── blog.html     # 单博客详情页
│           ├── blogs.html    # 博客列表页
│           ├── edit_post.html# 博文编辑页
│           ├── index.html    # 主页（最新博文）
│           ├── login.html    # 登录页
│           ├── new_blog.html # 新建博客页
│           ├── new_post.html # 新建博文页
│           └── registration/ # 注册相关模板
│               ├── login.html# 登录页（Django内置认证）
│               └── register.html # 注册页
├── db.sqlite3                # SQLite数据库文件
├── manage.py                 # Django命令行工具
├── README.md                 # readme文件
└── venv/                     # 虚拟环境目录

项目介绍
核心功能
用户认证：支持注册、登录、退出，登录后自动关联用户权限，未登录用户仅可浏览内容；
博客管理：登录用户可创建博客，所有用户可浏览博客列表及单博客详情；
博文操作：登录用户可发布 / 编辑自身博文，博客详情页仅展示当前博客关联的博文；
样式适配：采用 CSS 弹性布局优化页面样式，支持基础响应式设计，适配手机 / 电脑端。

技术栈
后端：Python 3.10+、Django 6.0
前端：HTML、CSS（静态样式）
数据库：SQLite（Django 内置）

现存局限
功能层面：仅实现基础博客功能，缺少博文分类、评论、富文本编辑等实用功能；
性能层面：未适配多用户并发场景，仅支持单用户操作；无分页 / 数据库索引优化，大数据量下加载效率下降；
体验层面：前端表单无即时验证（如空标题、内容过短提示），用户操作反馈不足；静态资源未压缩，生产环境加载耗时增加。

可优化方向
性能优化：添加分页功能（每页展示 10 篇博文）、为高频查询字段（date_published/owner）添加数据库索引；压缩 CSS/JS 静态资源，适配生产环境；
功能扩展：补充博文分类、评论、富文本编辑功能；增加邮件验证、密码重置等用户认证功能；
体验优化：添加前端表单即时验证，完善操作反馈提示；
稳定性优化：增加并发控制、全局异常捕获（404/500 错误页），提升多用户场景兼容性。