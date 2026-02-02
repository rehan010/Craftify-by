from django.forms import ModelForm
from App_Login.models import User, Profile

from django.contrib.auth.forms import UserCreationForm,AuthenticationForm

#UserProfileForm

class ProfileForm(ModelForm):
    class Meta:
        model = Profile
        exclude = ('user',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'w-full px-3 py-2 border rounded focus:ring-art-terra'
            })


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].widget.attrs.update({
            'class': 'w-full px-3 py-2 border rounded focus:ring-art-terra'
        })
        self.fields['password'].widget.attrs.update({
            'class': 'w-full px-3 py-2 border rounded focus:ring-art-terra'
        })
#SignUpForm
class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('email','password1','password2',)
    def __init__(self, *args, **kwargs):
        super(SignUpForm, self).__init__(*args, **kwargs)
        self.fields['email'].widget.attrs.update({'class': 'w-full px-3 py-2 border rounded focus:ring-art-terra'})
        self.fields['password1'].widget.attrs.update({'class': 'w-full px-3 py-2 border rounded focus:ring-art-terra'})
        self.fields['password2'].widget.attrs.update({'class': 'w-full px-3 py-2 border rounded focus:ring-art-terra'})