from django.db.models.signals import m2m_changed
from django.dispatch import receiver
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from .models import Post

@receiver(m2m_changed, sender=Post.categories.through)
def notify_subscribers(sender, instance, action, **kwargs):
    if action == "post_add":
        for category in instance.categories.all():
            for subscriber in category.subscribers.all():
                if subscriber.email:
                    html_content = render_to_string(
                        'email/new_post_notification.html',
                        {
                            'post': instance,
                            'username': subscriber.username,
                        }
                    )

                    msg = EmailMultiAlternatives(
                        subject=instance.title,
                        body=f'здравствуй, {subscriber.username}. Новая {"новость" if instance.post_type == "NW" else "статья"}',
                        from_email='newsporta1700@gmail.com',
                        to=[subscriber.email],
                    )
                    msg.attach_alternative(html_content, "text/html")
                    msg.send()