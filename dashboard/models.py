from django.db import models


class Temperatura(models.Model):
    valor = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.valor} °C @ {self.timestamp}"


def limitar_buffer(max_registros=100):
    total = Temperatura.objects.count()

    if total > max_registros:
        excesso = total - max_registros
        Temperatura.objects.order_by('timestamp')[:excesso].delete()

class Tensao(models.Model):
    valor = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.valor} V @ {self.timestamp}"


