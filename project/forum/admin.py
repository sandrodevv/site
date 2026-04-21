from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User

from .forms import CustomUserCreationForm
from .models import Celebrity, CelebrityPhoto, UserProfile

# Custom admin for User model using your CustomUserCreationForm
class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm  # Use your form for adding new users
    # Customize the fields shown when creating a user in Django admin.
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2'),
        }),
    )

class CelebrityPhotoInline(admin.StackedInline):
    model = CelebrityPhoto
    extra = 0
    exclude = ('uploader',)

class CelebrityAdmin(admin.ModelAdmin):
    inlines = [CelebrityPhotoInline]

    # Save inline celebrity photos and auto-fill uploader from celebrity creator.
    def save_formset(self, request, form, formset, change):
        instances = formset.save(commit=False)

        for obj in formset.deleted_objects:
            obj.delete()

        for obj in instances:
            if isinstance(obj, CelebrityPhoto) and not getattr(obj, 'uploader_id', None):
                obj.uploader = form.instance.created_by
            obj.save()

        formset.save_m2m()

class CelebrityPhotoAdmin(admin.ModelAdmin):
    list_display = ("celebrity", "uploader", "created_at")
    exclude = ('uploader',)

    # When adding/editing a photo directly, set uploader from celebrity owner.
    def save_model(self, request, obj, form, change):
        if not getattr(obj, 'uploader_id', None):
            obj.uploader = obj.celebrity.created_by
        super().save_model(request, obj, form, change)


admin.site.register(CelebrityPhoto, CelebrityPhotoAdmin)

# Unregister the default User admin
admin.site.unregister(User)

# Register User with your custom admin
admin.site.register(User, CustomUserAdmin)

# Register your other models as before
admin.site.register(UserProfile)
# admin.site.register(CelebrityPhoto)
admin.site.register(Celebrity, CelebrityAdmin)
