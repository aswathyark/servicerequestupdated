from django.contrib import admin
from .models import section,staff,booking
# Register your models here.
admin.site.register(section)
admin.site.register(staff)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['id','client_name','client_phone_num','client_email_id','staff_name','booking_date','booked_on']
admin.site.register(booking,BookingAdmin)


