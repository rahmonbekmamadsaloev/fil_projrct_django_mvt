from django.db import models

class Movie (models.Model):
    title = models.CharField (max_length=100)
    description = models.TextField()
    cover_image = models.ImageField()
    duration = models.IntegerField()
    coutry = models.CharField(max_length=50)
    director = models.CharField(max_length=50)
    genre = models.CharField(max_length=50)
    release_year = models.DateField()
    actors = models.ForeignKey('Actor', related_name='actor_movie', on_delete=models.CASCADE)
    
    def __str__(self):
        return self.title
    
    
class MovieActor (models.Model):
    movie= models.ForeignKey(Movie ,related_name='movie' ,on_delete=models.CASCADE)
    actor= models.ForeignKey("Actor" ,related_name='actor', on_delete=models.CASCADE )
    
    
class MoviTrailer (models.Model):
    file = models.FileField()
    movie= models.OneToOneField(Movie , related_name="muvi_t" , on_delete=models.CASCADE)
    
    
class Actor (models.Model):
    fullname = models.CharField(max_length=50)
    
    
    def __str__(self):
        return self.fullname
    
 
class Hall (models.Model):
    name = models.CharField(max_length=50)
    
    def __str__(self):
        return self.name
  


class Sessions (models.Model):
    movie = models.ForeignKey (Movie ,related_name='movies_sesion' ,on_delete=models.CASCADE)
    hole = models.ForeignKey (Hall ,related_name='sesion_holl' ,on_delete=models.CASCADE)
    show_time = models.DateTimeField ()
    is_active = models.BooleanField()
    
   
    
    
    
        