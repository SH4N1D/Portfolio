from django.db import models

# --- Projects Model ---
class projects_table(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='project_images/', blank=True, null=True)
    link = models.URLField(max_length=500, blank=True, null=True)

    def __str__(self):
        return self.title

# --- Certificates Model ---
class certificate_table(models.Model):
    
    # [NEW] Choices for the certificate type
    CERTIFICATE_TYPE_CHOICES = [
        ('COURSE', 'Course'),
        ('SKILL', 'Skill'),
        ('WORKSHOP', 'Workshop'),
        ('OTHER', 'Other'),
    ]

    title = models.CharField(max_length=250)
    issued_by = models.CharField(max_length=200)
    image = models.ImageField(upload_to='certificate_images/', blank=True, null=True)
    credential_link = models.URLField(max_length=500, blank=True, null=True)
    
    # [NEW] Type field with choices
    certificate_type = models.CharField(
        max_length=10,
        choices=CERTIFICATE_TYPE_CHOICES,
        default='COURSE'  # Default to 'Course'
    )

    def __str__(self):
        return f"{self.title} ({self.get_certificate_type_display()})"