# from django.db import models

# Create your models here.
from django.db import models


class Movie(models.Model):

    name = models.CharField(max_length=200)

    description = models.TextField()

    trailer_url = models.URLField()


    def __str__(self):

        return self.name


    def get_youtube_video_id(self):

        if "youtube.com/watch?v=" in self.trailer_url:

            return self.trailer_url.split("v=")[1].split("&")[0]


        elif "youtu.be/" in self.trailer_url:

            return self.trailer_url.split("youtu.be/")[1].split("?")[0]


        return None