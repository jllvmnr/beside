from django.db import models

class HelpRequest(models.Model):
    CATEGORY_CHOICES = [
        ('MED', 'Медицинская помощь'),
        ('FOOD', 'Продукты/Еда'),
        ('TRANS', 'Транспорт'),
        ('OTHER', 'Другое'),
    ]

    STATUS_CHOICES = [
        ('OPEN', 'Открыт'),
        ('IN_PROGRESS', 'В работе'),
        ('CLOSED', 'Закрыт'),
    ]

    title = models.CharField(max_length=255, verbose_name="Заголовок запроса")
    description = models.TextField(verbose_name="Подробное описание")
    category = models.CharField(
        max_length=5,
        choices=CATEGORY_CHOICES,
        default='OTHER',
        verbose_name="Категория помощи"
    )
    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default='OPEN',
        verbose_name="Статус"
    )
    contact_name = models.CharField(max_length=100, verbose_name="Имя для связи")
    contact_phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="Телефон")
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Запрос на Помощь"
        verbose_name_plural = "Запросы на Помощь"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} ({self.status})"