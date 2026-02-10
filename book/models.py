from django.db import models

# Create your models here.
class Post(models.Model):
	text =models.TextField()
	date_added = models.DateTimeField(auto_now_add=True)

def __str__(self):
	return self.text


class Comment(models.Model):
	topic = models.ForeignKey(Post, on_delete=models.CASCADE)
	text = models.TextField()
	date_added = models.DateTimeField(auto_now_add=True)

class Meta:
	verbose_name_plural = 'comments'
def __str__(self):
	return f"{self.text[:50]}..."
