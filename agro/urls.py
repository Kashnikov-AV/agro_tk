"""
URL configuration for agro project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.urls import path
from django.views.generic import RedirectView
from input_app import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='tk/')),
    path('tk/', views.TkListView.as_view(), name='tk-list'),
    path('tk/<int:pk>/blocks/', views.BlockListView.as_view(), name='block-list'),
    #path('tk/<int:pk>/block/<int:block>/', views.ValveListView.as_view(), name='block-detail'),
    path('tk/<int:pk>/block/<int:block>/valves/', views.ValveListView.as_view(), name='valve-list'),
    #path('tk/<int:pk>/block/<int:block>/valve/<int:valve>/', views.ValveDetailView.as_view(), name='valve-detail'),
    path('records/', views.RecordListView.as_view(), name='record-list'),
    #path('tk/<int:pk>/block/<int:block>/valve/<int:valve>/record/<int:record>/', views.RecordCreateView.as_view(), name='record-detail'),
    path('tk/<int:pk>/block/<int:block>/valve/<int:valve>/record/create/', views.RecordCreateView.as_view(), name='record-create'),
]
