from django.shortcuts import render
from django.views.generic import TemplateView
from django.contrib.auth.models import auth ,User
from mainapp.models import UserType, user_register, measurement, feedbk

class office_page(TemplateView):
    template_name="office/index.html"

class user_reg(TemplateView):
    template_name="office/cust_reg.html"
    def post(self,request,*arg,**kwargs):
        first_name=request.POST['first_name']
        print(first_name)
        mobile=request.POST['mobile']
        print(mobile)
        email=request.POST['email']
        print(email)
        state=request.POST['state']
        print(state)
        gender=request.POST['gender']
        print(gender)
        DateOfBirth=request.POST['DateOfBirth']
        print(DateOfBirth)
        pincode=request.POST['pincode']
        print(pincode)
        address=request.POST['address']
        print(address)
        username=request.POST['username']
        print(username)
        password=request.POST['password']
        print(password)
        try:
            user = User.objects.create_user(first_name=first_name,email=email,password=password,username=username,last_name='1')
            table_user=user_register()
            table_user.user =user
            table_user.mobile =mobile
            table_user.state =state
            table_user.DateOfBirth =DateOfBirth
            table_user.gender =gender
            table_user.address = address
            table_user.pincode=pincode
            table_user.save()
            usertype = UserType()
            usertype.user = user
            usertype.type ='customer'
            usertype.save()
            return render(request,'office/index.html',{'messages':" successfully registered"})
        except:
            messages = "Enter Another Username, user already exist"
            return render(request,'office/index.html',{'message':messages})
      

class measure_page(TemplateView):
    template_name="office/add_measure.html"
    def get_context_data(self,**kwargs):
        context = super(measure_page,self).get_context_data(**kwargs)
        # staff = add_staff.objects.get(user_id=self.request.user.id)
        see = user_register.objects.all()
        context['pro'] = see
        return context          
    
    def post(self, request, *arg, **kwargs):
        user = User.objects.get(id=self.request.user.id)
        id=request.GET['user_id']
        customer=user_register.objects.get(id=id)
        total = request.POST['total']
        lact_read = request.POST['lact_read']    
        clot_read = request.POST['clot_read']
        acidi_read = request.POST['acidi_read']
        gerber_read = request.POST['gerber_read']
        dateentry = request.POST['dateentry']


        measure = measurement()
        measure.user_id= user.id
        measure.customer_id=customer.id
        measure.lactometer = lact_read
        measure.clot_onboil = clot_read
        measure.acidity = acidi_read
        measure.gerber_test = gerber_read
        measure.total = total
        measure.dateentry = dateentry
        measure.save()

        return render(request, 'customer/index.html', {'message':" measurement successfully added"})

class customs(TemplateView):
    template_name="office/customers.html"
    def get_context_data(self,**kwargs):
        context = super(customs,self).get_context_data(**kwargs)
        # staff = add_staff.objects.get(user_id=self.request.user.id)
        see = user_register.objects.all()
        context['custom'] = see
        return context     

class view_feed(TemplateView):
   template_name = "office/view_fdbck.html"
   def get_context_data(self,**kwargs):
        context = super(view_feed,self).get_context_data(**kwargs)
        see = feedbk.objects.all()
        context['fee'] = see
        return context