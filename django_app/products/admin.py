from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price", "is_active", "created_at")
    list_filter = ("is_active", "created_at")
    search_fields = ("name", "description")
    ordering = ("-created_at",)
    readonly_fields = ("created_at", "updated_at")

    fieldsets = (
        ("Основное", {
            "fields": ("name", "description", "price"),
        }),
        ("Статус", {
            "fields": ("is_active",),
            "classes": ("collapse",),
        }),
        ("Служебное", {
            "fields": ("created_at", "updated_at"),
        }),
    )

    @admin.display(description="Цена с валютой")
    def formatted_price(self, obj):
        return f"{obj.price} ₽"