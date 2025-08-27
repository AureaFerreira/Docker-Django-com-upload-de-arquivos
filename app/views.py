from django.shortcuts import render, redirect
from .models import ArquivoUpload
from django.contrib import messages
import os

def lista_arquivos(request):
    arquivos = ArquivoUpload.objects.all().order_by('-data_upload')
    return render(request, 'upload.html', {'arquivos': arquivos})

def upload_arquivo(request):
    if request.method == 'POST' and request.FILES.get('arquivo'):
        arquivo = request.FILES['arquivo']
        novo_arquivo = ArquivoUpload(arquivo=arquivo)
        novo_arquivo.save()
        messages.success(request, 'Arquivo enviado com sucesso!')
    return redirect('lista_arquivos')

def deletar_arquivo(request, arquivo_id):
    if request.method == 'POST':
        try:
            arquivo = ArquivoUpload.objects.get(id=arquivo_id)
            if os.path.isfile(arquivo.arquivo.path):
                os.remove(arquivo.arquivo.path)
            arquivo.delete()
            messages.success(request, 'Arquivo deletado com sucesso!')
        except ArquivoUpload.DoesNotExist:
            messages.error(request, 'Arquivo não encontrado.')
    return redirect('lista_arquivos')