from django.db import models

class Registrada(models.Model):
    placa = models.CharField(max_length=10, primary_key=True)
    propietario = models.CharField(max_length=100)
    activo = models.BooleanField(default=True)

    class Meta:
        managed = False          # 👈 NO crear tabla
        db_table = 'registradas' # 👈 TU TABLA REAL

    def __str__(self):
        return f"{self.placa} - {self.propietario}"


class Entrada(models.Model):
    placa = models.CharField(max_length=15)
    entrada = models.DateTimeField(db_column='entrada_ts')
    salida = models.DateTimeField(db_column='salida_ts', null=True, blank=True)
    monto = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    procesada = models.BooleanField(default=False)

    class Meta:
        db_table = 'entradas'

    def __str__(self):
        return f"{self.placa} - {self.entrada}"
