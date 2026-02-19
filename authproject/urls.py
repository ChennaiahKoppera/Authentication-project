"""
URL configuration for authproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from testapp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home_page_view),
    path('java/',views.java_page_view),
    path('python/',views.python_page_view),
    path('aptitude/',views.aptitude_page_view),
    path('accounts/',include('django.contrib.auth.urls')),
    path('logout/',views.logout_view),
    path('signup/',views.signup_view),
    path('java/core/', views.java_core_view, name='java_core'),
    path('java/oops/', views.java_oops_view, name='java_oops'),
    path('java/collections/', views.java_collections_view, name='java_collections'),
    path('java/exception/', views.java_exception_view, name='java_exception'),
    path('python/core/', views.python_core_view, name='python_core'),
    path('python/oops/', views.python_oops_view, name='python_oops'),
    path('python/modules/', views.python_modules_view, name='python_modules'),
    path('python/ds/', views.python_exception_view, name='python_ds'),
    path('aptitude/core/', views.aptitude_core_view, name='aptitude_core'),
    path('aptitude/quant/', views.aptitude_quant_view, name='aptitude_quant'),
    path('aptitude/reasoning/', views.aptitude_reasoning_view, name='aptitude_reasoning'),
]
