from django.contrib import admin

from .models import Booking, MenuItem


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "price", "inventory")
    list_filter = ("category",)
    search_fields = ("title", "description")


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("name", "booking_date", "no_of_guests", "user")
    list_filter = ("booking_date",)
    search_fields = ("name", "user__username")
    readonly_fields = ("created_at",)
