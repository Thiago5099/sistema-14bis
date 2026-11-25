from django.db import models


class Aula(models.Model):
    data = models.DateField()
    conteudo = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)
    ofertas = models.ManyToManyField(
        'academico.Oferta', related_name='aulas'
    )

    def __str__(self):
        return f'Aula de {self.data:%d/%m/%Y}'


class Presenca(models.Model):
    aula = models.ForeignKey(
        Aula, on_delete=models.CASCADE, related_name='presencas'
    )
    aluno = models.ForeignKey(
        'alunos.Aluno', on_delete=models.PROTECT, related_name='presencas'
    )
    presente = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['aula', 'aluno'], name='unica_presenca_por_aula_aluno'
            )
        ]

    def __str__(self):
        return f'{self.aluno} - {self.aula}'