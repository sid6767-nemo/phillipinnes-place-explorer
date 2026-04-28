from django.db import models


class Place(models.Model):
    CATEGORY_CHOICES = [
        ('city', 'City'),
        ('beach', 'Beach'),
        ('island', 'Island'),
        ('diving', 'Diving'),
        ('mountain', 'Mountain'),
        ('heritage', 'Heritage'),
    ]

    name = models.CharField(max_length=100)
    province = models.CharField(max_length=100)
    region = models.CharField(max_length=100)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    best_time_to_visit = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name


class PlacePhoto(models.Model):
    place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name='photos')
    image = models.ImageField(upload_to='place_photos/')
    caption = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"{self.place.name} Photo"