from celery import shared_task
from django.core.mail import EmailMessage
from src.user.models import User
from src.cms.models import EmailTemplate
from django.core.mail import send_mail


@shared_task(bind=True)
def send_bulk_emails(self, template_id, recipient_type, selected_ids):
    try:
        template = EmailTemplate.objects.get(id=template_id)
        print("Template ID here: ", template_id)

        if recipient_type == 'all':
            recipients = User.objects.filter(is_staff=False)
        else:
            recipients = User.objects.filter(id__in=selected_ids)

        total = recipients.count()

        with open(template.html_file.path, 'r', encoding='utf-8') as f:
            html_content = f.read()

        sent = 0
        failed = 0

        for i, user in enumerate(recipients, 1):
            try:
                email = EmailMessage(
                    subject=template.subject,
                    body=html_content,
                    from_email=None,
                    to=[user.email],
                )
                email.content_subtype = 'html'
                email.send()

                sent += 1

            except Exception as e:
                print(f"Failed to send to {user.email}: {str(e)}")
                failed += 1

            self.update_state(
                state='PROGRESS',
                meta={
                    'progress': int((i / total) * 100),
                    'total': total,
                    'sent': sent,
                    'failed': failed,
                }
            )

        return {
            'status': 'completed',
            'sent': sent,
            'failed': failed,
            'total': total
        }

    except Exception as e:
        raise e

