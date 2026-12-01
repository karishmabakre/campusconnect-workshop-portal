
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
from django.utils import timezone
import os


class Workshop(models.Model):

    title = models.CharField(max_length=200)

    speaker_name = models.CharField(max_length=150)

    session_date = models.DateField()

    start_time = models.TimeField()

    end_time = models.TimeField()

    venue = models.CharField(max_length=200)

    seat_limit = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        errors = {}

        if self.session_date and self.session_date < timezone.localdate():
            errors['session_date'] = "Workshop date cannot be in the past."

        if self.start_time and self.end_time:
            if self.end_time <= self.start_time:
                errors['end_time'] = "End time must be after start time."

        if self.seat_limit is not None and self.seat_limit <= 0:
            errors['seat_limit'] = "Seat limit must be positive."

        if errors:
            raise ValidationError(errors)

    @property
    def status(self):
        if self.session_date < timezone.localdate():
            return "Completed"
        elif self.session_date == timezone.localdate():
            return "Today"
        return "Upcoming"

    def __str__(self):
        return self.title


def profile_image_path(instance, filename):
    return f"profile_images/user_{instance.user.id}/{filename}"


class Profile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    image = models.ImageField(
        upload_to='profile_images/',
        blank=True, 
        null=True
    )

    def __str__(self):
        return self.user.username




# What this implements:
# - Workshop title, speaker, date, time, venue, seat limit and description.
# - Positive seat capacity.
# - Prevents past workshop dates.
# - Ensures end time is after start time.
# - Dynamically calculates workshop status.
# - Connects a profile image to each registered user.