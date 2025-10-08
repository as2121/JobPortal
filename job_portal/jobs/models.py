from tkinter.constants import CASCADE

from django.db import models

class Jobs(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=100)
    salary_range = models.CharField(max_length=100)
    closing_date = models.DateField()

    def __str__(self):
        return self.title

class Application(models.Model):
    user_name =models.CharField(max_length=10)
    job=models.ForeignKey(Jobs,on_delete=models.CASCADE,related_name='application')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    resume = models.FileField(upload_to='resumes/')

    def __str__(self):
        return f"{self.name} - {self.job.title}"



