from django import forms
from django.contrib.auth.forms import UserChangeForm,UserCreationForm,AuthenticationForm
from django.contrib.auth.models import User

attrs={'class':'form-control'}

class UserLoginForm(AuthenticationForm):
    def __init__(self,*args,**kwargs):
        super(UserLoginForm,self).__init__(*args,**kwargs)

        user_name=forms.CharField(
            label='UserName',
            widget=forms.TextInput(attrs=attrs)
        )
        Password = forms.CharField(
            label='PassWord',
            widget=forms.TextInput(attrs=attrs)
        )


class UserCreateForm(UserCreationForm):

        first_name = forms.CharField(
            label='FirstName',
            widget=forms.TextInput(attrs=attrs)
        )
        last_name = forms.CharField(
            label='LastName',
            widget=forms.TextInput(attrs=attrs)
        )
        user_name = forms.CharField(
            label='UserName',
            widget=forms.TextInput(attrs=attrs)
        )
        email = forms.CharField(
            label='Email',
            widget=forms.EmailInput(attrs=attrs)
        )
        password1 = forms.CharField(
            label='PassWord',
            strip=False,
            widget=forms.PasswordInput(attrs=attrs)
        )
        password2 = forms.CharField(
            label='PassWord Confident',
            strip=False,
            widget=forms.PasswordInput(attrs=attrs)
        )

        class Meta(UserCreationForm.Meta):
            fields = ('first_name','last_name','user_name','email')


class ProfileForm(UserChangeForm):
    password = None
    class Meta:
        model=User
        fields=['first_name','last_name','email']
        widgets={
            'first_name':forms.TextInput(attrs=attrs),
            'last_name': forms.TextInput(attrs=attrs),
            'email': forms.EmailInput(attrs=attrs),
        }
