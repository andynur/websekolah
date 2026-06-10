from django.db import models

class Siswa(models.Model):
    nama = models.CharField(max_length=255)
    umur = models.IntegerField()

    class Meta:
        db_table = 'siswa'

    def __str__(self):
        return self.nama
