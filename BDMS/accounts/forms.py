from django import forms
from django.contrib.auth.forms import UserChangeForm
import re

from . import models

sex_list = (
    ('Male', 'Male'),
    ('Female', 'Female')
)
blood_group_list = (
    ('A+', 'A+'),
    ('A-', 'A-'),
    ('B+', 'B+'),
    ('B-', 'B-'),
    ('AB+', 'AB+'),
    ('AB-', 'AB-'),
    ('O+', 'O+'),
    ('O-','O-')
)
district_list=(
    ('Barguna ','বরগুনা'),
    ('Barisal ','বরিশাল '),
    ('Bhola','ভোলা'),
    ('Jhalokati ','ঝালকাঠি '),
    ('Patuakhali','পটুয়াখালী'),
    ('Pirojpur ','পিরোজপুর'),
    ('Bandarban ','বান্দরবান'),
    ('Brahmanbaria ','ব্রাহ্মণবাড়িয়া'),
    ('Chandpur ','চাঁদপুর'),
    ('Chittagong ','চট্টগ্রাম'),
    ('Comilla ','কুমিল্লা'),
    ('Coxs Bazar','কক্সবাজার'),
    ('Feni','ফেনী'),
    ('Khagrachhari ','খাগড়াছড়ি'),
    ('Lakshmipur ','লক্ষ্মীপুর '),
    ('Noakhali ','নোয়াখালী'),
    ('Rangamati ','রাঙ্গামাটি '),
    ('Dhaka',' 	ঢাকা'),
    ('Faridpur ','ফরিদপুর'),
    ('Gazipur ','গাজীপুর'),
    ('Gopalganj ','গোপালগঞ্জ'),
    ('Kishoreganj ','কিশোরগঞ্জ '),
    ('Madaripur ','মাদারীপুর'),
    ('Manikganj ','মানিকগঞ্জ '),
    ('Munshiganj','মুন্সীগঞ্জ'),
    ('Narayanganj ','নারায়ণগঞ্জ '),
    ('Narsingdi ','নরসিংদী'),
    ('Rajbari ','রাজবাড়ী '),
    ('Shariatpur','শরীয়তপুর'),
    ('Tangail ','টাঙ্গাইল '),
    ('Bagerhat ',' 	বাগেরহাট'),
    ('Chuadanga ','চুয়াডাঙ্গা '),
    ('Jessore ','যশোর'),
    ('Jhenaidah ','ঝিনাইদহ'),
    ('Khulna ','খুলনা'),
    ('Kushtia ','কুষ্টিয়া '),
    ('Magura ','মাগুরা '),
    ('Meherpur ','মেহেরপুর '),
    ('Narail','নড়াইল'),
    ('Satkhira ','সাতক্ষিরা'),
    ('Jamalpur','জামালপুর'),
    ('Mymensingh','ময়মনসিংহ'),
    ('Netrokona ','নেত্রকোনা'),
    ('Sherpur ','শেরপুর '),
    ('Bogra','বগুড়া'),
    ('Joypurhat ','জয়পুরহাট'),
    ('Naogaon ','নওগাঁ'),
    ('Natore','নাটোর'),
    ('Chapai Nawabganj ','চাঁপাই নবাবগঞ্জ '),
    ('Pabna','পাবনা'),
    ('Rajshahi ','রাজশাহী '),
    ('Sirajganj ', 'সিরাজগঞ্জ '),
    ('Dinajpur ', 'দিনাজপুর'),
    ('Gaibandha ', 'গাইবান্ধা'),
    ('Lalmonirhat ', 'লালমনিরহাট'),
    ('Kurigram ', 'কুড়িগ্রাম'),
    ('Nilphamari', 'নীলফামারী'),
    ('Panchagarh ', 'পঞ্চগড়'),
    ('Rangpur ', 'রংপুর'),
    ('Thakurgaon ', 'ঠাকুরগাঁও'),
    ('Habiganj ', 'হবিগঞ্জ'),
    ('Moulvibazar ', 'মৌলভীবাজার'),
    ('Sunamganj ', 'সুনামগঞ্জ'),
    ('Sylhet', 'সিলেট'),

)
class DonorsRegistrationForm(forms.Form):
    username = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'Username'}))
    full_name = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'full name'}))
    email = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'Email id'}))
    district = forms.ChoiceField(choices=district_list,required=False,widget=forms.Select())
    age = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder': 'age'}))
    sex = forms.ChoiceField(choices=sex_list,required=False,  widget=forms.Select())
    blood_group = forms.ChoiceField(choices=blood_group_list,required=False,widget=forms.Select())
    phone = forms.CharField(max_length=20, widget=forms.TextInput(attrs={'placeholder': 'Enter your Phone number'}))
    last_date_of_blood_donation = forms.CharField(max_length=20, widget=forms.TextInput(attrs={'placeholder': 'Enter date'}))
    address = forms.CharField(max_length=200,required=False,widget=forms.TextInput(attrs={'placeholder':'address'}))
    password1 = forms.CharField(max_length=20, required=False, widget=forms.PasswordInput(attrs={'placeholder': 'Password'}))
    password2 = forms.CharField(max_length=20, required=False, widget=forms.PasswordInput(attrs={'placeholder': 'Retype password'}))

    def check_space(self, username):
        for x in username:
            if x == ' ':
                return True

        return False

    def clean(self):
        username = self.cleaned_data.get('username')
        full_name = self.cleaned_data.get('full_name')
        email = self.cleaned_data.get('email')
        district = self.cleaned_data.get('district')
        age = self.cleaned_data.get('age')
        sex = self.cleaned_data.get('sex')
        blood_group= self.cleaned_data.get('blood_group')
        phone = self.cleaned_data.get('phone')
        address = self.cleaned_data.get('address')
        last_date_of_blood_donation = self.cleaned_data.get('last_date_of_blood_donation')
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')


        if len(username) < 1:
            raise forms.ValidationError('Enter username!')
        else:
            check_username_space = self.check_space(username)

            if check_username_space:
                raise forms.ValidationError('Space are not allowed in username!')
            else:
                username_exist = models.UserProfile.objects.filter(username__iexact=username).exists()

                if username_exist:
                    raise forms.ValidationError('Already sign up with this username! Please change and try again!')
                else:
                    if len(email) < 1:
                        raise forms.ValidationError('Enter your email address!')
                    else:
                        email_correction = re.match('^[_a-zA-Z0-9-]+(\.[_a-zA-Z0-9-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*(\.[a-zA-Z]{2,4})$', email)

                        if not email_correction:
                            raise forms.ValidationError('Email format not correct!')
                        else:
                            email_exist = models.UserProfile.objects.filter(email__iexact=email).exists()

                            if email_exist:
                                raise forms.ValidationError('Already sign up with this email! Please change and try again!')
                            else:
                                if len(password1) < 8:
                                    raise forms.ValidationError("Password is too short!")
                                else:
                                    if password1 != password2:
                                        raise forms.ValidationError("Password not matched!")



    def deploy(self):
        username = self.cleaned_data.get('username')
        full_name = self.cleaned_data.get('full_name')
        email = self.cleaned_data.get('email')
        district = self.cleaned_data.get('district')
        age = self.cleaned_data.get('age')
        sex = self.cleaned_data.get('sex')
        blood_group= self.cleaned_data.get('blood_group')
        phone = self.cleaned_data.get('phone')
        address = self.cleaned_data.get('address')
        last_date_of_blood_donation = self.cleaned_data.get('last_date_of_blood_donation')
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')


        user = models.UserProfile(username=username, email=email,user_type='Donors',full_name=full_name,district=district,age=age,sex=sex,blood_group=blood_group,phone=phone,address=address,last_date_of_blood_donation=last_date_of_blood_donation)
        user.set_password(password1)
        user.save()


class HospitalRegistrationForm(forms.Form):
    username = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder':'Enter your username'}))
    full_name = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder':'Enter Hospital name'}))
    email = forms.CharField(max_length=100,required=False,widget=forms.TextInput(attrs={'placeholder':'Email..'}))
    phone = forms.CharField(max_length=20, widget=forms.TextInput(attrs={'placeholder': 'Phone number'}))
    district = forms.ChoiceField(choices=district_list, required=False,widget=forms.Select())
    address = forms.CharField(max_length=200,required=False,widget=forms.TextInput(attrs={'placeholder':'Enter your Address'}))
    amount_of_A_positive_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'A+ blood '}))
    amount_of_A_negative_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'A- blood '}))
    amount_of_B_positive_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'B+ blood '}))
    amount_of_B_negative_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'B- blood'}))
    amount_of_AB_positive_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'AB+ blood'}))
    amount_of_AB_negative_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'AB- blood'}))
    amount_of_O_positive_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'O+ blood '}))
    amount_of_O_negative_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'O- blood '}))
    password1 = forms.CharField(max_length=20, required=False, widget=forms.PasswordInput(attrs={'placeholder': 'Password'}))
    password2 = forms.CharField(max_length=20, required=False, widget=forms.PasswordInput(attrs={'placeholder': 'Retype password'}))


    def check_space(self, username):
        for x in username:
            if x == ' ':
                return True

        return False


    def clean(self):
        username = self.cleaned_data.get('username')
        full_name = self.cleaned_data.get('full_name')
        email = self.cleaned_data.get('email')
        district = self.cleaned_data.get('district')
        phone = self.cleaned_data.get('phone')
        address = self.cleaned_data.get('address')
        amount_of_A_positive_blood = self.cleaned_data.get('amount_of_A_positive_blood')
        amount_of_A_negative_blood = self.cleaned_data.get('amount_of_A_nagative_blood')
        amount_of_B_positive_blood = self.cleaned_data.get('amount_of_B_positive_blood')
        amount_of_B_negative_blood = self.cleaned_data.get('amount_of_B_nagative_blood')
        amount_of_AB_positive_blood = self.cleaned_data.get('amount_of_AB_positive_blood')
        amount_of_AB_negative_blood = self.cleaned_data.get('amount_of_AB_nagative_blood')
        amount_of_O_positive_blood = self.cleaned_data.get('amount_of_O_positive_blood')
        amount_of_O_negative_blood = self.cleaned_data.get('amount_of_O_nagative_blood')

        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')


        if len(username) < 1:
            raise forms.ValidationError('Enter username!')
        else:
            check_username_space = self.check_space(username)

            if check_username_space:
                raise forms.ValidationError('Space are not allowed in username!')
            else:
                username_exist = models.UserProfile.objects.filter(username__iexact=username).exists()

                if username_exist:
                    raise forms.ValidationError('Already sign up with this username! Please change and try again!')
                else:
                    if len(email) < 1:
                        raise forms.ValidationError('Enter your email address!')
                    else:
                        email_correction = re.match('^[_a-zA-Z0-9-]+(\.[_a-zA-Z0-9-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*(\.[a-zA-Z]{2,4})$', email)

                        if not email_correction:
                            raise forms.ValidationError('Email format not correct!')
                        else:
                            email_exist = models.UserProfile.objects.filter(email__iexact=email).exists()

                            if email_exist:
                                raise forms.ValidationError('Already sign up with this email! Please change and try again!')
                            else:
                                if len(password1) < 8:
                                    raise forms.ValidationError("Password is too short!")
                                else:
                                    if password1 != password2:
                                        raise forms.ValidationError("Password not matched!")


    def deploy(self):

        username = self.cleaned_data.get('username')
        full_name = self.cleaned_data.get('full_name')
        email = self.cleaned_data.get('email')
        district = self.cleaned_data.get('district')
        phone = self.cleaned_data.get('phone')
        address = self.cleaned_data.get('address')
        amount_of_A_positive_blood = self.cleaned_data.get('amount_of_A_positive_blood')
        amount_of_A_negative_blood = self.cleaned_data.get('amount_of_A_nagative_blood')
        amount_of_B_positive_blood = self.cleaned_data.get('amount_of_B_positive_blood')
        amount_of_B_negative_blood = self.cleaned_data.get('amount_of_B_nagative_blood')
        amount_of_AB_positive_blood = self.cleaned_data.get('amount_of_AB_positive_blood')
        amount_of_AB_negative_blood = self.cleaned_data.get('amount_of_AB_nagative_blood')
        amount_of_O_positive_blood = self.cleaned_data.get('amount_of_O_positive_blood')
        amount_of_O_negative_blood = self.cleaned_data.get('amount_of_O_nagative_blood')

        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')



        user = models.UserProfile(username=username, email=email,user_type='Hospital',full_name=full_name,district=district,phone=phone,address=address,amount_of_A_positive_blood=amount_of_A_positive_blood ,amount_of_A_negative_blood =amount_of_A_negative_blood,amount_of_B_positive_blood=amount_of_B_positive_blood,
                                  amount_of_B_negative_blood=amount_of_B_negative_blood,amount_of_AB_positive_blood=amount_of_AB_positive_blood,amount_of_AB_negative_blood=amount_of_AB_negative_blood,
                                  amount_of_O_positive_blood=amount_of_O_positive_blood,amount_of_O_negative_blood=amount_of_O_negative_blood)
        user.set_password(password1)
        user.save()


class BloodBankRegistrationForm(forms.Form):
    username = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder':'Enter your username'}))
    full_name = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder':'Enter Blood Bank name'}))
    email = forms.CharField(max_length=100,required=False,widget=forms.TextInput(attrs={'placeholder':'Email..'}))
    phone = forms.CharField(max_length=20, widget=forms.TextInput(attrs={'placeholder': 'Phone number'}))
    district = forms.ChoiceField(choices=district_list, required=False,widget=forms.Select())
    address = forms.CharField(max_length=200,required=False,widget=forms.TextInput(attrs={'placeholder':'Enter your Address'}))
    amount_of_A_positive_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'A+ blood '}))
    amount_of_A_negative_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'A- blood '}))
    amount_of_B_positive_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'B+ blood '}))
    amount_of_B_negative_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'B- blood'}))
    amount_of_AB_positive_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'AB+ blood'}))
    amount_of_AB_negative_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'AB- blood'}))
    amount_of_O_positive_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'O+ blood '}))
    amount_of_O_negative_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'O- blood '}))
    password1 = forms.CharField(max_length=20, required=False, widget=forms.PasswordInput(attrs={'placeholder': 'Password'}))
    password2 = forms.CharField(max_length=20, required=False, widget=forms.PasswordInput(attrs={'placeholder': 'Retype password'}))


    def check_space(self, username):
        for x in username:
            if x == ' ':
                return True

        return False


    def clean(self):
        username = self.cleaned_data.get('username')
        full_name = self.cleaned_data.get('full_name')
        email = self.cleaned_data.get('email')
        district = self.cleaned_data.get('district')
        phone = self.cleaned_data.get('phone')
        address = self.cleaned_data.get('address')
        amount_of_A_positive_blood = self.cleaned_data.get('amount_of_A_positive_blood')
        amount_of_A_negative_blood = self.cleaned_data.get('amount_of_A_nagative_blood')
        amount_of_B_positive_blood = self.cleaned_data.get('amount_of_B_positive_blood')
        amount_of_B_negative_blood = self.cleaned_data.get('amount_of_B_nagative_blood')
        amount_of_AB_positive_blood = self.cleaned_data.get('amount_of_AB_positive_blood')
        amount_of_AB_negative_blood = self.cleaned_data.get('amount_of_AB_nagative_blood')
        amount_of_O_positive_blood = self.cleaned_data.get('amount_of_O_positive_blood')
        amount_of_O_negative_blood = self.cleaned_data.get('amount_of_O_nagative_blood')

        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')


        if len(username) < 1:
            raise forms.ValidationError('Enter username!')
        else:
            check_username_space = self.check_space(username)

            if check_username_space:
                raise forms.ValidationError('Space are not allowed in username!')
            else:
                username_exist = models.UserProfile.objects.filter(username__iexact=username).exists()

                if username_exist:
                    raise forms.ValidationError('Already sign up with this username! Please change and try again!')
                else:
                    if len(email) < 1:
                        raise forms.ValidationError('Enter your email address!')
                    else:
                        email_correction = re.match('^[_a-zA-Z0-9-]+(\.[_a-zA-Z0-9-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*(\.[a-zA-Z]{2,4})$', email)

                        if not email_correction:
                            raise forms.ValidationError('Email format not correct!')
                        else:
                            email_exist = models.UserProfile.objects.filter(email__iexact=email).exists()

                            if email_exist:
                                raise forms.ValidationError('Already sign up with this email! Please change and try again!')
                            else:
                                if len(password1) < 8:
                                    raise forms.ValidationError("Password is too short!")
                                else:
                                    if password1 != password2:
                                        raise forms.ValidationError("Password not matched!")



    def deploy(self):
        username = self.cleaned_data.get('username')
        full_name = self.cleaned_data.get('full_name')
        email = self.cleaned_data.get('email')
        district = self.cleaned_data.get('district')
        phone = self.cleaned_data.get('phone')
        address = self.cleaned_data.get('address')
        amount_of_A_positive_blood = self.cleaned_data.get('amount_of_A_positive_blood')
        amount_of_A_negative_blood = self.cleaned_data.get('amount_of_A_nagative_blood')
        amount_of_B_positive_blood = self.cleaned_data.get('amount_of_B_positive_blood')
        amount_of_B_negative_blood = self.cleaned_data.get('amount_of_B_nagative_blood')
        amount_of_AB_positive_blood = self.cleaned_data.get('amount_of_AB_positive_blood')
        amount_of_AB_negative_blood = self.cleaned_data.get('amount_of_AB_nagative_blood')
        amount_of_O_positive_blood = self.cleaned_data.get('amount_of_O_positive_blood')
        amount_of_O_negative_blood = self.cleaned_data.get('amount_of_O_nagative_blood')
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')


        user = models.UserProfile(username=username, email=email,user_type='Blood Bank',full_name=full_name,district=district,phone=phone,address=address,amount_of_A_positive_blood=amount_of_A_positive_blood ,amount_of_A_negative_blood =amount_of_A_negative_blood,amount_of_B_positive_blood=amount_of_B_positive_blood,
                                  amount_of_B_negative_blood=amount_of_B_negative_blood,amount_of_AB_positive_blood=amount_of_AB_positive_blood,amount_of_AB_negative_blood=amount_of_AB_negative_blood,
                                  amount_of_O_positive_blood=amount_of_O_positive_blood,amount_of_O_negative_blood=amount_of_O_negative_blood)
        user.set_password(password1)
        user.save()


class EditProfileFormforDoner(forms.ModelForm):
    username = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'Username'}))
    full_name = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'full name'}))
    email = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'Email id'}))
    district = forms.ChoiceField(choices=district_list,required=False,widget=forms.Select())
    age = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder': 'age'}))
    sex = forms.ChoiceField(choices=sex_list,required=False,  widget=forms.Select())
    blood_group = forms.ChoiceField(choices=blood_group_list,required=False,widget=forms.Select())
    phone = forms.CharField(max_length=20, widget=forms.TextInput(attrs={'placeholder': 'phone number'}))
    last_date_of_blood_donation = forms.CharField(max_length=20, widget=forms.TextInput(attrs={'placeholder': 'Enter date'}))
    address = forms.CharField(max_length=200,required=False,widget=forms.TextInput(attrs={'placeholder':'address'}))


    class Meta:
        model = models.UserProfile
        fields = ('username', 'full_name', 'email', 'district', 'age', 'sex', 'blood_group', 'phone', 'last_date_of_blood_donation',
                  'address')


    def check_space(self, username):
        for x in username:
            if x == ' ':
                return True

        return False

    def clean(self):
        username = self.cleaned_data.get('username')
        full_name = self.cleaned_data.get('full_name')
        email = self.cleaned_data.get('email')
        district = self.cleaned_data.get('district')
        age = self.cleaned_data.get('age')
        sex = self.cleaned_data.get('sex')
        blood_group= self.cleaned_data.get('blood_group')
        phone = self.cleaned_data.get('phone')
        address = self.cleaned_data.get('address')


        if len(username) < 1:
            raise forms.ValidationError('Enter username!')
        else:
            check_username_space = self.check_space(username)

            if check_username_space:
                raise forms.ValidationError('Space are not allowed in username!')
            else:
                if len(email) < 1:
                    raise forms.ValidationError('Enter your email address!')
                else:
                    email_correction = re.match('^[_a-zA-Z0-9-]+(\.[_a-zA-Z0-9-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*(\.[a-zA-Z]{2,4})$', email)

                    if not email_correction:
                        raise forms.ValidationError('Email format not correct!')



class EditProfileFormforHospital(forms.ModelForm):
    username = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'Username'}))
    full_name = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'full name'}))
    email = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'Email id'}))
    district = forms.ChoiceField(choices=district_list,required=False,widget=forms.Select())
    phone = forms.CharField(max_length=20, widget=forms.TextInput(attrs={'placeholder': 'phone number'}))
    address = forms.CharField(max_length=200,required=False,widget=forms.TextInput(attrs={'placeholder':'address'}))
    amount_of_A_positive_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'A+ blood '}))
    amount_of_A_negative_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'A- blood '}))
    amount_of_B_positive_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'B+ blood '}))
    amount_of_B_negative_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'B- blood'}))
    amount_of_AB_positive_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'AB+ blood'}))
    amount_of_AB_negative_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'AB- blood'}))
    amount_of_O_positive_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'O+ blood '}))
    amount_of_O_negative_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'O- blood '}))


    class Meta:
        model = models.UserProfile
        fields = ('username', 'full_name', 'email', 'district', 'phone',
                  'address', 'amount_of_A_positive_blood', 'amount_of_A_negative_blood', 'amount_of_B_positive_blood', 'amount_of_B_negative_blood',
                  'amount_of_AB_positive_blood', 'amount_of_AB_negative_blood', 'amount_of_O_positive_blood', 'amount_of_O_negative_blood')


    def check_space(self, username):
        for x in username:
            if x == ' ':
                return True

        return False

    def clean(self):
        username = self.cleaned_data.get('username')
        full_name = self.cleaned_data.get('full_name')
        email = self.cleaned_data.get('email')
        district = self.cleaned_data.get('district')


        phone = self.cleaned_data.get('phone')
        address = self.cleaned_data.get('address')

        amount_of_A_positive_blood = self.cleaned_data.get('amount_of_A_positive_blood')
        amount_of_A_negative_blood = self.cleaned_data.get('amount_of_A_nagative_blood')
        amount_of_B_positive_blood = self.cleaned_data.get('amount_of_B_positive_blood')
        amount_of_B_negative_blood = self.cleaned_data.get('amount_of_B_nagative_blood')
        amount_of_AB_positive_blood = self.cleaned_data.get('amount_of_AB_positive_blood')
        amount_of_AB_negative_blood = self.cleaned_data.get('amount_of_AB_nagative_blood')
        amount_of_O_positive_blood = self.cleaned_data.get('amount_of_O_positive_blood')
        amount_of_O_negative_blood = self.cleaned_data.get('amount_of_O_nagative_blood')


        if len(username) < 1:
            raise forms.ValidationError('Enter username!')
        else:
            check_username_space = self.check_space(username)

            if check_username_space:
                raise forms.ValidationError('Space are not allowed in username!')
            else:
                if len(email) < 1:
                    raise forms.ValidationError('Enter your email address!')
                else:
                    email_correction = re.match('^[_a-zA-Z0-9-]+(\.[_a-zA-Z0-9-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*(\.[a-zA-Z]{2,4})$', email)

                    if not email_correction:
                        raise forms.ValidationError('Email format not correct!')


class EditProfileFormforBloodBank(forms.ModelForm):
    username = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'Username'}))
    full_name = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'full name'}))
    email = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'Email id'}))
    district = forms.ChoiceField(choices=district_list,required=False,widget=forms.Select())


    phone = forms.CharField(max_length=20, widget=forms.TextInput(attrs={'placeholder': 'phone number'}))

    address = forms.CharField(max_length=200,required=False,widget=forms.TextInput(attrs={'placeholder':'address'}))
    amount_of_A_positive_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'A+ blood '}))
    amount_of_A_negative_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'A- blood '}))
    amount_of_B_positive_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'B+ blood '}))
    amount_of_B_negative_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'B- blood'}))
    amount_of_AB_positive_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'AB+ blood'}))
    amount_of_AB_negative_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'AB- blood'}))
    amount_of_O_positive_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'O+ blood '}))
    amount_of_O_negative_blood = forms.IntegerField(widget=forms.NumberInput(attrs={'placeholder':'O- blood '}))


    class Meta:
        model = models.UserProfile
        fields = ('username', 'full_name', 'email', 'district', 'phone',
                  'address', 'amount_of_A_positive_blood', 'amount_of_A_negative_blood', 'amount_of_B_positive_blood', 'amount_of_B_negative_blood',
                  'amount_of_AB_positive_blood', 'amount_of_AB_negative_blood', 'amount_of_O_positive_blood', 'amount_of_O_negative_blood')


    def check_space(self, username):
        for x in username:
            if x == ' ':
                return True

        return False

    def clean(self):
        username = self.cleaned_data.get('username')
        full_name = self.cleaned_data.get('full_name')
        email = self.cleaned_data.get('email')
        district = self.cleaned_data.get('district')
        phone = self.cleaned_data.get('phone')
        address = self.cleaned_data.get('address')
        amount_of_A_positive_blood = self.cleaned_data.get('amount_of_A_positive_blood')
        amount_of_A_negative_blood = self.cleaned_data.get('amount_of_A_nagative_blood')
        amount_of_B_positive_blood = self.cleaned_data.get('amount_of_B_positive_blood')
        amount_of_B_negative_blood = self.cleaned_data.get('amount_of_B_nagative_blood')
        amount_of_AB_positive_blood = self.cleaned_data.get('amount_of_AB_positive_blood')
        amount_of_AB_negative_blood = self.cleaned_data.get('amount_of_AB_nagative_blood')
        amount_of_O_positive_blood = self.cleaned_data.get('amount_of_O_positive_blood')
        amount_of_O_negative_blood = self.cleaned_data.get('amount_of_O_nagative_blood')


        if len(username) < 1:
            raise forms.ValidationError('Enter username!')
        else:
            check_username_space = self.check_space(username)

            if check_username_space:
                raise forms.ValidationError('Space are not allowed in username!')
            else:
                if len(email) < 1:
                    raise forms.ValidationError('Enter your email address!')
                else:
                    email_correction = re.match('^[_a-zA-Z0-9-]+(\.[_a-zA-Z0-9-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*(\.[a-zA-Z]{2,4})$', email)

                    if not email_correction:
                        raise forms.ValidationError('Email format not correct!')


user_type = (
    ('Blood Bank', 'Blood Bank'),
    ('Hospital', 'Hospital'),
    ('Donors', 'Donors')
)


class SearchForm(forms.Form):
    user_type = forms.ChoiceField(choices=user_type, required=False,widget=forms.Select())
    district = forms.ChoiceField(choices=district_list,required=False,widget=forms.Select())
    blood_group = forms.ChoiceField(choices=blood_group_list,required=False,widget=forms.Select())


    def clean(self):
        user_type = self.cleaned_data.get('user_type')
        district = self.cleaned_data.get('district')
        blood_group = self.cleaned_data.get('blood_group')


    def search(self):
        user_type = self.cleaned_data.get('user_type')
        district = self.cleaned_data.get('district')
        blood_group = self.cleaned_data.get('blood_group')

        return user_type, district, blood_group
