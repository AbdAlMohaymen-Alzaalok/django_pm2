from django.shortcuts import render,redirect
from django.views.generic import CreateView
from . import forms
from django.urls import reverse_lazy,reverse
from django.contrib.auth import login
from django.contrib.auth.views import login_required

class UserCreate(CreateView):
    form_class = forms.UserCreateForm
    template_name = 'registration/register.html'

    def get_success_url(self):
        login(self.request,self.object)
        return reverse('list')


@login_required()
def edit_form(request):
    if request.method == 'POST':
        form=forms.ProfileForm(request.POST,instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form=forms.ProfileForm(instance=request.user)
        return render(request,'profile.html',{
            'form':form
        })

