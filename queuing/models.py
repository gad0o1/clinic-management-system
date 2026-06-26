from django.db import models

class appointments(models.Model):
    patient = models.ForeignKey(
        'patients.patient',
        on_delete=models.CASCADE,
        related_name='appointments'
    )
    appointment_date = models.DateTimeField()
    status = models.CharField(max_length=20, choices=[
        ('scheduled', 'Scheduled'),
        ('completed', 'Completed'),
        ('canceled', 'Canceled'),
    ], default='scheduled')

    def __str__(self):
        return f"Appointment for {self.patient.full_name} on {self.appointment_date}"