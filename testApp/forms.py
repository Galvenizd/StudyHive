import re

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

def _is_name(word):
    """CapLetter followed by optional letters."""
    return word[:1].isupper() and word.isalpha()


def _is_initial(word):
    """A single capital letter, optionally followed by a period."""
    return bool(re.fullmatch(r"[A-Z]\.?", word))

class SignUpForm(UserCreationForm):
    full_name = forms.CharField(max_length=300, required=True, label="Full Name")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("full_name", "username", "password1", "password2")

    def clean_full_name(self):
        # Capitalize the first letter of each word so "maria cruz" is accepted.
        words = [w[0].upper() + w[1:] for w in self.cleaned_data["full_name"].split()]

        if len(words) not in (2, 3):
            raise forms.ValidationError(
                "Enter a first name, an optional middle name or initial, and a last name."
            )

        first, last = words[0], words[-1]
        mid = words[1] if len(words) == 3 else None

        if not _is_name(first):
            raise forms.ValidationError("First name must contain letters only.")
        if not _is_name(last):
            raise forms.ValidationError("Last name must contain letters only.")
        if mid and not (_is_name(mid) or _is_initial(mid)):
            raise forms.ValidationError("Middle name must be a name or a single initial.")

        return " ".join(words)

    def clean_username(self):
        username = self.cleaned_data["username"].strip()
        if not re.fullmatch(r"[A-Za-z0-9@.+\-_]{3,30}", username):
            raise forms.ValidationError(
                "Username must be 3 to 30 characters: letters, numbers and @ . + - _ only."
            )
        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError("That username is already taken.")
        return username

    def save(self, commit=True):
        user = super().save(commit=False)
        words = self.cleaned_data["full_name"].split()
        user.first_name = " ".join(words[:-1])  # first name plus middle, if given
        user.last_name = words[-1]
        if commit:
            user.save()
        return user