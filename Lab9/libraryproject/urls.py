from django.contrib import admin
from django.urls import path, include
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('books/lab9/', include('apps.lab9module.urls')),
    path('books/', include('apps.bookmodule.urls')),
    path('users/', include('apps.usermodule.urls')),
]