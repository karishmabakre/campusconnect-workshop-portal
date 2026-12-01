
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from django.utils import timezone
import os

from .models import Workshop, Profile


class WorkshopForm(forms.ModelForm):

    class Meta:
        model = Workshop

        fields = [
            'title',
            'speaker_name',
            'session_date',
            'start_time',
            'end_time',
            'venue',
            'seat_limit',
            'description',
        ]

        widgets = {
            'session_date': forms.DateInput(
                attrs={'type': 'date', 'class': 'form-control'}
            ),

            'start_time': forms.TimeInput(
                attrs={'type': 'time', 'class': 'form-control'}
            ),

            'end_time': forms.TimeInput(
                attrs={'type': 'time', 'class': 'form-control'}
            ),

            'description': forms.Textarea(
                attrs={'rows': 4, 'class': 'form-control'}
            ),
        }

    def clean_title(self):
        title = self.cleaned_data['title'].strip()

        if not title:
            raise ValidationError("Workshop title is required.")

        return title

    def clean_speaker_name(self):
        speaker = self.cleaned_data['speaker_name'].strip()

        if not speaker:
            raise ValidationError("Speaker name is required.")

        return speaker

    def clean_session_date(self):
        date = self.cleaned_data['session_date']

        if date < timezone.localdate():
            raise ValidationError("Select today or a future date.")

        return date

    def clean_seat_limit(self):
        seats = self.cleaned_data['seat_limit']

        if seats <= 0:
            raise ValidationError("Seat limit must be positive.")

        return seats

    def clean(self):
        cleaned_data = super().clean()

        start = cleaned_data.get('start_time')
        end = cleaned_data.get('end_time')

        if start and end and end <= start:
            self.add_error(
                'end_time',
                "End time must be later than start time."
            )

        return cleaned_data


class SignupForm(UserCreationForm):

    email = forms.EmailField(required=True)

    image = forms.ImageField(
        required=False,
        widget=forms.ClearableFileInput(
            attrs={
                'class': 'form-control',
                'accept': 'image/jpeg,image/png,image/webp'
            }
        )
    )

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'password1',
            'password2',
        ]

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError(
                "This email is already registered."
            )

        return email

    def clean_image(self):
        image = self.cleaned_data.get('image')

        if not image:
            return image

        allowed_extensions = [
            '.jpg', '.jpeg', '.png', '.webp'
        ]

        extension = os.path.splitext(image.name)[1].lower()

        if extension not in allowed_extensions:
            raise ValidationError(
                "Only JPG, JPEG, PNG and WEBP images are allowed."
            )

        if image.size > 2 * 1024 * 1024:
            raise ValidationError(
                "Image size must not exceed 2 MB."
            )

        return image

    def save(self, commit=True):
        user = super().save(commit=False)

        user.email = self.cleaned_data['email']

        if commit:
            user.save()

        return user


class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = ['image']

        widgets = {
            'image': forms.ClearableFileInput(
                attrs={
                    'class': 'form-control',
                    'accept': 'image/jpeg,image/png,image/webp'
                }
            )
        }

    def clean_image(self):
        image = self.cleaned_data.get('image')

        if not image:
            return image

        allowed_extensions = [
            '.jpg', '.jpeg', '.png', '.webp'
        ]

        extension = os.path.splitext(image.name)[1].lower()

        if extension not in allowed_extensions:
            raise ValidationError(
                "Only JPG, JPEG, PNG and WEBP images are allowed."
            )

        if image.size > 2 * 1024 * 1024:
            raise ValidationError(
                "Image size must not exceed 2 MB."
            )

        return image



# Important: We validate image extension and size here. Pillow is also installed, and Django's ImageField checks that the uploaded file is a valid image. This prevents accepting a renamed non-image file just because its extension looks correct.