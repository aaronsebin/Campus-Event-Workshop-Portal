
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.utils import timezone
from datetime import timedelta

from .models import Workshop, Profile


class WorkshopForm(forms.ModelForm):

    class Meta:
        model = Workshop
        fields = [
            'title',
            'speaker_name',
            'session_date',
            'venue',
            'seat_capacity',
            'description'
        ]

        widgets = {
            'session_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'}
            ),
            'description': forms.Textarea(
                attrs={'rows': 4}
            ),
        }

    def clean_session_date(self):
        session_date = self.cleaned_data['session_date']

        if session_date < timezone.now():
            raise forms.ValidationError(
                "Workshop date must be in the future."
            )

        return session_date

    def clean_seat_capacity(self):
        capacity = self.cleaned_data['seat_capacity']

        if capacity <= 0:
            raise forms.ValidationError(
                "Seat capacity must be greater than zero."
            )

        return capacity


class SignupForm(UserCreationForm):

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'password1',
            'password2'
        ]

    def clean_email(self):
        email = self.cleaned_data['email']

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "This email address is already registered."
            )

        return email


class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = ['profile_picture']

    def clean_profile_picture(self):
        picture = self.cleaned_data.get('profile_picture')

        if picture:
            allowed_extensions = ['jpg', 'jpeg', 'png', 'webp']
            extension = picture.name.rsplit('.', 1)[-1].lower()

            if extension not in allowed_extensions:
                raise forms.ValidationError(
                    "Only JPG, JPEG, PNG and WEBP images are allowed."
                )

            max_size = 2 * 1024 * 1024

            if picture.size > max_size:
                raise forms.ValidationError(
                    "Image size must not exceed 2 MB."
                )

        return picture
