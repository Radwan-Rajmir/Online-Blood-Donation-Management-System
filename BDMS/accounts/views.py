from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm , UserChangeForm, PasswordChangeForm
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate,logout, update_session_auth_hash
from django.views import View
from . import forms
from django.contrib.auth.mixins import LoginRequiredMixin
from . import models
from django.http import JsonResponse
from django.db.models import Q
from django.contrib.auth.views import login


def custom_login(request):
    if request.user.is_authenticated():
        return redirect('accounts:home')
    else:
        template_name = 'accounts/login.html'
        return login(request, template_name=template_name)


def about_us(request):


    if request.user.is_authenticated():
       return redirect('accounts:home')

    return render(request,'accounts/about_us.html')


@login_required
def home(request):
    return render(request,'accounts/home.html')


class donorsRegistration(View):


    template_name = 'accounts/donors_reg_form.html'

    def get(self, request):
        if request.user.is_authenticated():
         return redirect('accounts:home')



        form = forms.DonorsRegistrationForm()

        variables = {
            'form': form,
        }

        return render(request, self.template_name, variables)

    def post(self, request):
        if request.user.is_authenticated():
         return redirect('accounts:home')
        form = forms.DonorsRegistrationForm(request.POST or None)

        if form.is_valid():
            form.deploy()


        variables = {
            'form': form,
        }

        return render(request, self.template_name, variables)


class hospitalRegistration(View):
    template_name = 'accounts/hospital_reg_form.html'

    def get(self, request):
        if request.user.is_authenticated():
         return redirect('accounts:home')
        form = forms.HospitalRegistrationForm

        variables = {
            'form': form,
        }

        return render(request, self.template_name, variables)

    def post(self, request):
        if request.user.is_authenticated():
         return redirect('accounts:home')
        form = forms.HospitalRegistrationForm(request.POST or None)

        if form.is_valid():
            form.deploy()


        variables = {
            'form': form,
        }

        return render(request, self.template_name, variables)


class bloodBankRegistration(View):
    template_name = 'accounts/blood_bank_reg_form.html'

    def get(self, request):

        if request.user.is_authenticated():
         return redirect('accounts:home')

        form = forms.BloodBankRegistrationForm

        variables = {
            'form': form,
        }

        return render(request, self.template_name, variables)

    def post(self, request):

        if request.user.is_authenticated():
         return redirect('accounts:home')


        form = forms.BloodBankRegistrationForm(request.POST or None)

        if form.is_valid():
            form.deploy()


        variables = {
            'form': form,
        }

        return render(request, self.template_name, variables)


@login_required
def view_profile(request):
    args = {}
    return render(request,'accounts/profile.html', args)


class edit_profile(LoginRequiredMixin, View):
    template_name = 'accounts/edit_profile.html'

    def get(self,request):
        form=None

        if request.user.user_type=='Donors':
            form = forms.EditProfileFormforDoner(instance=request.user)

        if request.user.user_type=='Hospital':
            form = forms.EditProfileFormforHospital(instance=request.user)

        if request.user.user_type=='Blood Bank':
            form = forms.EditProfileFormforBloodBank(instance=request.user)


        variables = {
            'form':form,
        }

        return render(request, self.template_name, variables)

    def post(self,request):
        form=None

        if request.user.user_type=='Donors':
            form = forms.EditProfileFormforDoner(request.POST or None,instance=request.user)

        if request.user.user_type=='Hospital':
            form = forms.EditProfileFormforHospital(request.POST or None,instance=request.user)

        if request.user.user_type=='Blood Bank':
            form = forms.EditProfileFormforBloodBank(request.POST or None,instance=request.user)



        if form.is_valid():
            form.save()

        variables = {
            'form':form,
        }

        return render(request, self.template_name, variables)


@login_required
def change_password(request):
    if request.method=='POST':
        form = PasswordChangeForm(data=request.POST, user=request.user)


        if form.is_valid():
            form.save()
            update_session_auth_hash(request,form.user)
            return redirect('/account/profile')

        args = {'form':form}
        return render(request,'accounts/change_password.html', args)
    else:
        form = PasswordChangeForm(user=request.user)

        args = {'form':form}
        return render(request,'accounts/change_password.html', args)


def search(request):
    form = forms.SearchForm()


    if request.method == 'POST':
        form = forms.SearchForm(request.POST or None)

        if form.is_valid():
            user_type, district, blood_group = form.search()

            print(user_type)
            print(district)
            print(blood_group)

            # datas = None
            donars = None
            hospitals = None
            banks = None
            if user_type == 'Donors':
                donars = models.UserProfile.objects.filter(Q(user_type=user_type) & Q(district=district) & Q(blood_group=blood_group))
                print(donars)
            if user_type == 'Hospital':
                hospitals = models.UserProfile.objects.filter(Q(user_type=user_type) & Q(district=district))
            if user_type == 'Blood Bank':
                banks = models.UserProfile.objects.filter(Q(user_type=user_type) & Q(district=district))

            # print(datas)

            args = {
                'form': form,
                'donars': donars,
                'hospitals': hospitals,
                'banks': banks,
            }

            return render(request,'accounts/search.html', args)

    args = {'form':form}
    return render(request,'accounts/search.html', args)



from .emails import email_sent

def sent_email(request):

    to_email = request.GET.get('to_email')

    if to_email:

        x = email_sent(to_email)

        if x:
            data = {
                'status': 'success',
                'to_email': to_email
            }

            return JsonResponse(data)
        else:
            data = {
                'status': 'error'
            }

            return JsonResponse(data)
    else:
        data = {
            'status': 'error'
        }

        return JsonResponse(data)
