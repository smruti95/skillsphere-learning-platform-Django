# certificates/tasks.py
from celery import shared_task
from django.core.files.base import ContentFile
from io import BytesIO
from reportlab.pdfgen import canvas
from .models import Certificate
from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_certificate_email(user_email, course_title):
    subject = "Your Certificate is Ready!"
    message = f"Congratulations! Your certificate for '{course_title}' is ready to download."
    from_email = None 
    recipient_list = [user_email]

    send_mail(subject, message, from_email, recipient_list)
    return f"Email sent to {user_email}"

@shared_task
def generate_certificate_pdf(cert_id):
    cert = Certificate.objects.get(pk=cert_id)

    # Generate PDF
    buffer = BytesIO()
    p = canvas.Canvas(buffer)
    p.setFont("Helvetica-Bold", 20)
    p.drawString(100, 750, "Certificate of Completion")
    p.setFont("Helvetica", 14)
    p.drawString(100, 700, f"This certifies that {cert.user.get_full_name()} has completed:")
    p.drawString(100, 680, f"{cert.course.title}")
    p.drawString(100, 650, f"Issued on: {cert.issued_at.strftime('%Y-%m-%d')}")
    p.showPage()
    p.save()

    pdf_content = buffer.getvalue()
    buffer.close()
    cert.pdf_file.save(f"certificate_{cert.id}.pdf", ContentFile(pdf_content))
    cert.save()

    
    send_certificate_email.delay(cert.user.email, cert.course.title)

    return cert.id

