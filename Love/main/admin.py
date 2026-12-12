from django.contrib import admin
from .models import BucketItem, DateInvitationResponse, Moment, MomentPhoto


class MomentPhotoInline(admin.TabularInline):
    model = MomentPhoto
    extra = 0


@admin.register(Moment)
class MomentAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'period', 'category_names', 'location')
    list_filter = ('period',)
    search_fields = ('title', 'description', 'location')
    inlines = (MomentPhotoInline,)

    @admin.display(description='Категорії')
    def category_names(self, moment):
        return moment.get_category_display()


@admin.register(BucketItem)
class BucketItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_completed', 'created_at')
    list_filter = ('is_completed',)
    search_fields = ('title',)


@admin.register(DateInvitationResponse)
class DateInvitationResponseAdmin(admin.ModelAdmin):
    list_display = (
        'submitted_at',
        'attending',
        'food',
        'main_events_display',
        'event_details_display',
        'comment_preview',
    )
    list_filter = ('attending',)
    search_fields = ('food', 'comment')
    date_hierarchy = 'submitted_at'

    @admin.display(description='Основні події')
    def main_events_display(self, response):
        if not isinstance(response.main_events, list):
            return '—'
        return ', '.join(str(event) for event in response.main_events) or '—'

    @admin.display(description='Деталі подій')
    def event_details_display(self, response):
        if not isinstance(response.event_details, dict):
            return '—'
        details = []
        for event, choices in response.event_details.items():
            if isinstance(choices, list):
                choices = ', '.join(str(choice) for choice in choices)
            details.append(f'{event}: {choices}')
        return '; '.join(details) or '—'

    @admin.display(description='Коментар')
    def comment_preview(self, response):
        if len(response.comment) > 80:
            return f'{response.comment[:77]}...'
        return response.comment or '—'
