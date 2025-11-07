from django.db import models

class Applicant(models.Model):
    full_name = models.CharField(max_length=255)
    primary_email = models.EmailField()
    secondary_email = models.EmailField(blank=True, null=True)
    github_repo_link = models.URLField(blank=True, null=True)
    internship_start = models.DateField()
    internship_end = models.DateField()
    time_zone = models.CharField(max_length=64, default='Asia/Kolkata')
    shared_in_team_chat = models.BooleanField(default=False)
    emailed_jenny = models.BooleanField(default=False)
    submission_screenshot = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} ({self.primary_email})"
