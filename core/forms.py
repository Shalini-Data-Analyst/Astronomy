from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import CelestialObject, Profile, Inquiry
class SignUpForm(UserCreationForm):
    first_name = forms.CharField(max_length=50, required=True)
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ("first_name", "username", "email", "password1", "password2")
    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account already uses this email.")
        return email
class ObjectForm(forms.ModelForm):
    class Meta:
        model = CelestialObject
        fields = ("name", "category", "description", "distance", "diameter", "image_url", "featured")
class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("image", "bio")
    def clean_image(self):
        image = self.cleaned_data.get("image")
        if image:
            if image.size > 2 * 1024 * 1024:
                raise forms.ValidationError("Image must be 2 MB or smaller.")
            if image.content_type not in ["image/jpeg", "image/png", "image/webp"]:
                raise forms.ValidationError("Upload a JPG, PNG or WEBP image.")
        return image
class InquiryForm(forms.ModelForm):
    class Meta:
        model = Inquiry
        fields = ("name", "email", "subject", "message")
