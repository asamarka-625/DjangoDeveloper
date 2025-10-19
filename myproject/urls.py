# Внешние зависимости
from django.contrib import admin
from django.urls import path, re_path, include
# Внутренние модули
from hello import views as hello_views



product_patterns = [
    path("", hello_views.products),
    path("new", hello_views.new),
    path("top", hello_views.top)
]

urlpatterns = [
    path('', hello_views.index, name='home'),
    path('about', hello_views.about, kwargs={"name": "Tom", "age": 38}, name='about'),
    path('contact', hello_views.contact),
    path('details', hello_views.details),
    # path('user/<str:name>/<int:age>', hello_views.user, name='user'),
    re_path(r"^user/(?P<name>\D+)/(?P<age>\d+)", hello_views.user),
    re_path(r"^user/(?P<name>\D+)", hello_views.user),
    re_path(r"^user", hello_views.user),
    path("products/", include(product_patterns)),
    path("agent", hello_views.agent),
    path("set", hello_views.set),
    path("get", hello_views.get),
    path('admin/', admin.site.urls)
]
