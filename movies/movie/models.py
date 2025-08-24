from django.db import models

class Movie_info(models.Model):
    title = models.CharField(max_length=20, null=False )
    D_O_P=models.IntegerField()
    description= models.TextField() 
    active=models.BooleanField(null=False)

    def __str__(self):
        return self.title