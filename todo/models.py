from django.db import models
CHOICES = {
    "True":'Ha',
    "false":"Yoq"

}
# Create your models here.
class Ads(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.CharField(max_length=100)
    image = models.FileField(upload_to='images/', null=True, blank=True)
    created_at = models.TimeField(auto_now_add=True)
    is_published = models.CharField(choices=CHOICES)
    
    def __str__(self):
        return self.title