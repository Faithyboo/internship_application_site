from django.db import models
from django.contrib.auth.models import User

class Application(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    DOMAIN_CHOICES = [
        ('Software Development', 'Software Development'),
        ('Web Development', 'Web Development'),
        ('Data Analytics', 'Data Analytics'),
        ('Cybersecurity', 'Cybersecurity'),
        ('Graphic Design', 'Graphic Design'),
        ('Digital Marketing', 'Digital Marketing'),
        ('Artificial Intelligence', 'Artificial Intelligence'),
        ('Networking', 'Networking'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    date_of_birth = models.DateField()
    school_name = models.CharField(max_length=100)
    level_of_study = models.CharField(max_length=50)
    field_of_study = models.CharField(max_length=50)
    internship_domain = models.CharField(max_length=50, choices=DOMAIN_CHOICES)
    start_date = models.DateField()
    end_date = models.DateField()
    reason_for_applying = models.TextField()
    cv = models.FileField(upload_to='cvs/')
    recommendation_letter = models.FileField(upload_to='recommendations/')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.status}"
