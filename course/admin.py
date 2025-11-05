from django.contrib import admin
from django.contrib.admin import ModelAdmin
from course.models import Course, Instructor


@admin.register(Course)
class CourseAdmin(ModelAdmin):
    list_display = ('id', 'title', 'price', 'created_at')
    list_display_links = ('id', 'title')
    search_fields = ('title', 'description')
    list_filter = ('created_at',)
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'
    list_per_page = 20


    fieldsets = (
        ('Asosiy maʼlumotlar', {
            'fields': ('title', 'description')
        }),
        ('Narx va vaqt', {
            'fields': ('price', 'created_at')
        }),
    )


@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'email', 'phone', 'specialization', 'joined_date')
    list_display_links = ('id', 'full_name')
    search_fields = ('full_name', 'email', 'specialization')
    list_filter = ('joined_date',)
    ordering = ('-joined_date',)
    date_hierarchy = 'joined_date'
    list_per_page = 20


    fieldsets = (
        ('Asosiy maʼlumotlar', {
            'fields': ('full_name', 'email', 'phone')
        }),
        ('Mutaxassislik va qo‘shilgan sana', {
            'fields': ('specialization', 'joined_date')
        }),
    )
