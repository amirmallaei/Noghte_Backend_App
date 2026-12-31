from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth import get_user_model
from user.models import UserProfile


User = get_user_model()


class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    extra = 0
    max_num = 1


class UserAdmin(BaseUserAdmin):
    ordering = ['id']
    inlines = [UserProfileInline]

    list_display = [
        'phone_number',
        'first_name',
        'last_name',
    ]

    fieldsets = (
        ('Authentication', {
            'fields': ('phone_number', 'password')
        }),
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'email')
        }),
        ('Permissions', {
            'fields': (
                'is_active',
                'is_staff',
                'is_superuser',
                'groups',
                'user_permissions',
            )
        }),
        ('Important Dates', {
            'fields': ('last_login', 'date_joined')
        }),
    )


admin.site.register(User, UserAdmin)
