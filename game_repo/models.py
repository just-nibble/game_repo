from django.db import models
from django.utils.text import slugify
# Create your models here.


class Game(models.Model):
    title = models.CharField(max_length=20, blank=True, null=True)
    genre = models.CharField(max_length=10, blank=True, null=True)
    platform = models.CharField(max_length=10, blank=True, null=True)
    slug = models.SlugField(blank=True, null=True)

    def __str__(self):
        return('{}'.format(self.title))

    def save(self, *args, **kwargs):
    	self.slug = slugify(self.title)
    	super(Game, self).save()

    class Meta:
    	ordering = ('title',)
