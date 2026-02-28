from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError

class Actor(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Имя")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    fee = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Гонорар")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Exhibition(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название")
    description = models.TextField(blank=True)
    start_date = models.DateField(verbose_name="Дата начала")
    end_date = models.DateField(verbose_name="Дата окончания")
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return self.title
    
class Event(models.Model):

    EVENT_TYPES = [
        ('cinema', 'Кино'),
        ('theatre', 'Театр'),
        ('show', 'Шоу'),
        ('concert', 'Концерт'),
        ('other', 'Другое'),
    ]

    title = models.CharField(max_length=255, verbose_name="Название")
    event_type = models.CharField(max_length=20, choices=EVENT_TYPES)
    date = models.DateTimeField(verbose_name="Дата и время")

    # Если NULL — мероприятие организовано центром
    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='organized_events',
        verbose_name="Организатор (клиент)"
    )

    script = models.TextField(blank=True, verbose_name="Сценарий")
    actors = models.ManyToManyField(Actor, blank=True)
    exhibitions = models.ManyToManyField(Exhibition, blank=True)

    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class EventRequest(models.Model):

    STATUS_CHOICES = [
        ('pending', 'На рассмотрении'),
        ('approved', 'Согласовано'),
        ('rejected', 'Отказано'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='requests',
        verbose_name="Пользователь"
    )

    title = models.CharField(max_length=255, verbose_name="Название мероприятия")
    description = models.TextField(verbose_name="Описание")

    preferred_date = models.DateTimeField(verbose_name="Желаемая дата")

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name="Статус"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Заявка от {self.user.full_name} — {self.title}"
    
class Billboard(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название афиши")

    start_date = models.DateTimeField(verbose_name="Начало периода")
    end_date = models.DateTimeField(verbose_name="Конец периода")

    events = models.ManyToManyField(Event, related_name='billboards')

    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if self.start_date >= self.end_date:
            raise ValidationError("Дата начала должна быть раньше даты окончания")

    def __str__(self):
        return f"{self.title} ({self.start_date.date()} - {self.end_date.date()})"

    class Meta:
        ordering = ['-start_date']