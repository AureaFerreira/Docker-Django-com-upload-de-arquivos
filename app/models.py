from django.db import models

class ArquivoUpload(models.Model):
    nome = models.CharField(max_length=255, blank=True)
    arquivo = models.FileField(upload_to='uploads/')
    data_upload = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome or self.arquivo.name

    def save(self, *args, **kwargs):
        if not self.nome:
            self.nome = self.arquivo.name
        super().save(*args, **kwargs)