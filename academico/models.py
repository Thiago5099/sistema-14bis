from django.conf import settings
from django.db import models
from django.utils import timezone


class Curso(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)

    def __str__(self):
        return self.nome


class Disciplina(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome


class CursoDisciplina(models.Model):
    """Disciplinas de cada curso, com carga horária e faltas permitidas."""

    curso = models.ForeignKey(
        Curso, on_delete=models.CASCADE, related_name='disciplinas_do_curso'
    )
    disciplina = models.ForeignKey(
        Disciplina, on_delete=models.PROTECT, related_name='cursos_da_disciplina'
    )
    carga_horaria = models.PositiveIntegerField()
    faltas_permitidas = models.PositiveIntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['curso', 'disciplina'], name='unico_curso_disciplina'
            )
        ]

    def __str__(self):
        return f'{self.curso} - {self.disciplina}'


class Turma(models.Model):
    class Status(models.TextChoices):
        NAO_INICIADA = 'nao_iniciada', 'Não iniciada'
        EM_ANDAMENTO = 'em_andamento', 'Em andamento'
        CONCLUIDA = 'concluida', 'Concluída'

    curso = models.ForeignKey(
        Curso, on_delete=models.PROTECT, related_name='turmas'
    )
    disciplina = models.ForeignKey(
        Disciplina, on_delete=models.PROTECT, related_name='turmas'
    )
    nome = models.CharField(max_length=50)
    descricao = models.TextField(blank=True)
    periodo = models.CharField(max_length=30)
    ano = models.PositiveSmallIntegerField()
    status = models.CharField(
        max_length=15, choices=Status.choices, default=Status.NAO_INICIADA
    )

    def __str__(self):
        return self.nome


class StatusAluno(models.TextChoices):
    """Status compartilhado por AlunoCurso e AlunoTurma."""

    EM_ANDAMENTO = 'em_andamento', 'Em andamento'
    CONCLUIDO = 'concluido', 'Concluído'
    CANCELADO_TRANCADO = 'cancelado_trancado', 'Cancelado/Trancado'
    TRANSFERIDO = 'transferido', 'Transferido'
    DESISTENTE = 'desistente', 'Desistente'


class AlunoCurso(models.Model):
    aluno = models.ForeignKey(
        'alunos.Aluno', on_delete=models.PROTECT, related_name='cursos_do_aluno'
    )
    curso = models.ForeignKey(
        Curso, on_delete=models.PROTECT, related_name='alunos_do_curso'
    )
    status = models.CharField(
        max_length=20, choices=StatusAluno.choices, default=StatusAluno.EM_ANDAMENTO
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['aluno', 'curso'], name='unico_aluno_curso'
            )
        ]

    def __str__(self):
        return f'{self.aluno} - {self.curso}'


class AlunoTurma(models.Model):
    aluno = models.ForeignKey(
        'alunos.Aluno', on_delete=models.PROTECT, related_name='turmas_do_aluno'
    )
    turma = models.ForeignKey(
        Turma, on_delete=models.PROTECT, related_name='alunos_da_turma'
    )
    status = models.CharField(
        max_length=20, choices=StatusAluno.choices, default=StatusAluno.EM_ANDAMENTO
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['aluno', 'turma'], name='unico_aluno_turma'
            )
        ]

    def __str__(self):
        return f'{self.aluno} - {self.turma}'


class AlunoDisciplina(models.Model):
    """Progresso do aluno em cada disciplina do curso."""

    class Status(models.TextChoices):
        EM_ANDAMENTO = 'em_andamento', 'Em andamento'
        CONCLUIDA = 'concluida', 'Concluída'

    aluno = models.ForeignKey(
        'alunos.Aluno', on_delete=models.PROTECT, related_name='disciplinas_do_aluno'
    )
    curso = models.ForeignKey(Curso, on_delete=models.PROTECT)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.PROTECT)
    status = models.CharField(
        max_length=15, choices=Status.choices, default=Status.EM_ANDAMENTO
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['aluno', 'curso', 'disciplina'],
                name='unico_aluno_curso_disciplina',
            )
        ]

    def __str__(self):
        return f'{self.aluno} - {self.disciplina}'


class Oferta(models.Model):
    """Professor + disciplina + turma. Criada ao registrar a aula."""

    professor = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='ofertas'
    )
    disciplina = models.ForeignKey(Disciplina, on_delete=models.PROTECT)
    turma = models.ForeignKey(
        Turma, on_delete=models.PROTECT, related_name='ofertas'
    )
    data_inicio = models.DateField(default=timezone.localdate)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['professor', 'disciplina', 'turma'],
                name='unica_oferta',
            )
        ]

    def __str__(self):
        return f'{self.professor} - {self.disciplina} - {self.turma}'