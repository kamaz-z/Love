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
    list_display = ('attending', 'food', 'submitted_at')
    list_filter = ('attending',)
    search_fields = ('food', 'comment')
