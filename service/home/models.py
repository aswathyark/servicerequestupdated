from django.db import models

# Create your models here.
class section(models.Model):
    sec_name=models.CharField(max_length=100)
    sec_desc=models.TextField()
    def __str__(self):
        return (self.sec_name)
class staff(models.Model):
    staff_name=models.CharField(max_length=100)
    sec_name=models.ForeignKey(section,on_delete=models.CASCADE)
    staff_img=models.ImageField(upload_to='pictures')
    def __str__(self):
        return 'Mr' +' '+ self.staff_name
class booking(models.Model):
    client_name=models.CharField(max_length=255)
    client_phone_num=models.CharField(max_length=100)
    client_email_id=models.EmailField()
    staff_name=models.ForeignKey(staff,on_delete=models.CASCADE)
    booking_date=models.DateField(max_length=100)
    booked_on=models.DateField(auto_now=True)
    def __str__(self):
        return (self.client_name)