from django.db import models

class Moment(models.Model):
    CATEGORY_CHOICES = [
        ('important', '⭐ Важлива подія'),
        ('default', '🎈 Затишний момент'),
        ('funny', '😹 Смішно'),
        ('romantic', 'романтично'),



    ]

    PERIOD_CHOICES = [
        ('0-3', '0–3 місяці'),
        ('3-6', '3–6 місяців'),
        ('6-9', '6–9 місяців'),
        ('9-12', '9–12 місяців'),
        ('1plus', '1+ рік'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    period = models.CharField(max_length=10, choices=PERIOD_CHOICES, default='0-3')
    category = models.JSONField(default=list)
    location = models.CharField(max_length=150, blank=True, null=True)
    image = models.ImageField(upload_to='moments_photos/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if isinstance(self.category, str):
            self.category = [self.category]
        elif not isinstance(self.category, list):
            self.category = []
        super().save(*args, **kwargs)

    def get_category_labels(self):
        labels = dict(self.CATEGORY_CHOICES)
        if not isinstance(self.category, list):
            return []
        return [labels.get(value, value) for value in self.category]

    def get_category_display(self):
        return ' · '.join(self.get_category_labels())


class MomentPhoto(models.Model):
    moment = models.ForeignKey(
        Moment,
        on_delete=models.CASCADE,
        related_name='photos',
    )
    image = models.ImageField(upload_to='moments_photos/gallery/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Фото для {self.moment.title}'


class BucketItem(models.Model):
    title = models.CharField(max_length=255)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class DateInvitationResponse(models.Model):
    attending = models.BooleanField(default=False)
    main_events = models.JSONField(default=list)
    event_details = models.JSONField(default=dict)
    food = models.CharField(max_length=100)
    comment = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-submitted_at',)

    def __str__(self):
        answer = 'Так' if self.attending else 'Ні'
        return f'{answer} - {self.submitted_at:%Y-%m-%d %H:%M}'
