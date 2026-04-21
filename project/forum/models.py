from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.validators import MinValueValidator, MaxValueValidator



class UserProfile(models.Model):
    """Extended user profile with reputation and statistics."""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    reputation_score = models.IntegerField(default=0)
    profile_picture = models.ImageField(upload_to='profile_pictures/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"

    class Meta:
        ordering = ['-reputation_score']


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)




class Celebrity(models.Model):
    """Main celebrity entity that users create and review."""
    name = models.CharField(max_length=25)
    bio = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_celebrities')
    average_rating = models.FloatField(default=0.0)
    total_ratings = models.IntegerField(default=0)
    total_photos = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    # image = models.ImageField(upload_to="celebrity_photos/", blank=False, null=False)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Celebrities'
        indexes = [
            models.Index(fields=['name']),
            models.Index(fields=['-average_rating']),
        ]



class CelebrityPhoto(models.Model):
    """Photos uploaded by users for celebrities."""
    celebrity = models.ForeignKey(
        Celebrity,
        on_delete=models.CASCADE,
        related_name='photos'
    )
    image = models.ImageField(upload_to='celebrity_photos/')
    uploader = models.ForeignKey(User, on_delete=models.CASCADE, related_name='uploaded_photos')
    created_at = models.DateTimeField(auto_now_add=True)

  

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Celebrity Photos'
        indexes = [
            models.Index(fields=['celebrity']),
        ]

