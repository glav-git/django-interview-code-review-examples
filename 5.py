from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        profile = UserProfile.objects.create(user=instance)

        # Send welcome email
        send_mail(
            'Welcome!',
            'Welcome to our platform',
            'noreply@example.com',
            [instance.email]
        )

        # Create default settings
        UserSettings.objects.create(user=instance)

        # Add to default group
        default_group = Group.objects.get(name='Users')
        instance.groups.add(default_group)
