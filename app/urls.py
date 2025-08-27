from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_arquivos, name='lista_arquivos'),
    path('upload/', views.upload_arquivo, name='upload_arquivo'),
    path('deletar/<int:arquivo_id>/', views.deletar_arquivo, name='deletar_arquivo'),
]