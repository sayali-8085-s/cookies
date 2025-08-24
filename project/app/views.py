
from django.shortcuts import render ,redirect
from django.urls import reverse
from urllib.parse import urlencode
# from.models import student,Query
from.models import *

# Create your views here.
# def landing(req):
#     print('hello')
#     print(req.COOKIES)
#     req.set_cookie('key','value')
#     req.set_cookie('name','say')
#     req.set_cookie('city','value')
#     data = HttpResponse('hii.html')
#     data.set_cookies('name','say')
#     return data

from django.http import HttpResponse

# def landing(request):
#     print("hello")
#     print(request.COOKIES)  # ✅ request contains cookies

#     # ✅ Create response object
#     response = HttpResponse("hii.html")

#     # ✅ Set cookies on response, not on request
#     response.set_cookie('key', 'value')
#     response.set_cookie('name', 'say')
#     response.set_cookie('city', 'indore')

#     return response

def landing(req):
    return render(req,'landing.html')



def register(req):
    if req.method =='POST':
        n=req.POST.get('name')
        e=req.POST.get('email')
        d=req.FILES.get('document')
        p=req.POST.get('passw')
        cp=req.POST.get('c_passw')

        
        data=student.objects.filter(email=e)
        if data:
            msg="email already exist"
        
            return render(req, 'landing.html', {'msg': msg})
        else:
            if p ==cp:
                student.objects.create(name=n,email=e,document=d,passw=p,c_passw=cp)
                msg ="reg sucess"
                # return render(req, 'landing.html', {'msg': msg})
                return redirect('login')
        

            else:
                    msg ="pass and cpass not match"
                    return render(req, 'landing.html',{'msg':msg,'name':n,'email':e,'document':d})
    else:   
        return render(req,'landing.html',{'register':'register'})





def login(req):
   if req.method=='POST':
       e=req.POST.get('email',)
       p=req.POST.get('passw')
       data=student.objects.filter(email=e)
       if data:
           user=student.objects.get(email=e)
           passs= user.passw
           if(passs==p):
            # data={ 'id': user.id,'name':user.name,'email':user.email ,'document':user.document,'passw':user.passw}
            # return render(req,'userdashboard.html',{'data':data})
           
            req.session['id']=user.id
            url = reverse('dashboard')
            return redirect(url)

            # return redirect('dashboard', pk=user.id)
           else:
               msg="pass not matched"
               return render(req, 'login.html', {'msg': msg})  
       else:
            msg="email id not register"

            return render(req, 'landing.html', {'msg': msg})
       
   else:
       return render(req,'login.html')
   