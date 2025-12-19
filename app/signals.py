from django.dispatch import receiver
from django.core.mail import send_mail
from app.models import *
from django.db.models.signals import post_save,post_delete
import os
@receiver(post_save,sender=User)
def signals_sending_mail(sender,instance,created,**kwargs):
    if created:
        send_mail('Registration',
                       'Registration success',
                       'rakshithasannira2003@gmail',
                       [instance.email],
                       fail_silently=True)


        
@receiver(post_delete,sender=Profile)
def signals_profile_pic(sender,instance,**kwargs):
    if instance.profile_pic:
        filepath=instance.profile_pic.path
        if os.path.isfile(filepath):
            os.remove(filepath)
            