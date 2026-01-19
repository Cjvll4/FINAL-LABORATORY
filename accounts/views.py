from django.urls import reverse_lazy
from django.views import View
from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model

User = get_user_model()

# Secret code for admin
ADMIN_CODE = "SAFEHAVEN123"

class SignUp(View):
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('login')

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        role = request.POST.get('role')
        admin_code = request.POST.get('admin_code')
        phone_number = request.POST.get('phone_number')
        age = request.POST.get('age')


        if password1 != password2:
            return render(request, self.template_name, {
                'error': 'Passwords do not match'
            })


        user = User.objects.create_user(username=username, password=password1)
        user.is_staff = False


        if role == "admin":
            if admin_code == ADMIN_CODE:
                user.is_staff = True
            else:
                user.delete()
                return render(request, self.template_name, {
                    'error': 'Invalid admin code'
                })

        user.save()

        # TODO: save phone_number & age to profile model if you have one

        return redirect(self.success_url)
