from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'age', 'phone_number')

class CustomUserChangeForm(UserChangeForm):   # ✅ fixed inheritance
    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'age', 'phone_number')
