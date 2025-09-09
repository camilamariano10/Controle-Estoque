from django.db import models
class Produto(models.Model):
	nome = models.CharField(max_length=100)
	preco = models.DecimalField(max_digits=10, decimal_places=2)
	quantidade = models.IntegerField()
	descricao = models.TextField(blank=True)
	fabricante = models.CharField(max_length=100, blank=True)
	def __str__(self): 
		return self.nome

# Create your models here.
