from email import message
from django.shortcuts import render, redirect
from cart.cart import Cart
from django.http import HttpResponse
from cart.views import *
from payment.forms import PaymentForm
from store.views import *
import requests
import json
from decimal import *
from django.template.loader import render_to_string
from django.core.mail import send_mail, BadHeaderError


# Create your views here.
def CartView(request):
    return render(request, 'payment/home.html')

def orange(request):
    
    context = {'form': PaymentForm()}
    return render(request, 'payment/orange.html',context)

def mtn(request):
    return render(request, 'payment/mtn.html')

def bitcn(request):
    return render(request, 'payment/bitcn.html')

def mtn_momo(request):
    cart = Cart(request)
    total = cart.get_total_price()
    total = int(total)
    
    if request.method == 'POST':
        paymentForm = PaymentForm(request.POST)
        if paymentForm.is_valid():
            pay = PaymentForm()
            pay.firstname = paymentForm.cleaned_data['firstname']
            pay.lastname = paymentForm.cleaned_data['lastname']
            pay.email = paymentForm.cleaned_data['email']
            pay.phone = paymentForm.cleaned_data['phone']

            url = 'https://mesomb.hachther.com/api/v1.0/payment/online/'
        
            headers = {
            "X-MeSomb-Application": "235257865110163d529d8e96e3010886cf29543f",
            "version": "v1.0",
            "Accept": "application/json"
            }

            data = {
            "service": "ORANGE",
            "amount": total,
            "payer": pay.phone,
            "reference": 'dream',
            "fees": 'true',
            "conversion": 'false',
            "currency": "XAF",
            "country": "CM",
            "message": "string",
            "redirect": "http://127.0.0.1:8000/payment/",
            "customer": {
                "email": pay.email,
                "phone": pay.phone,
                "town": "string",
                "region": "string",
                "country": "string",
                "first_name": pay.firstname,
                "last_name": pay.lastname,
                "address": "string"
            },
    
            }
            response = requests.post(url, json=data, headers=headers)

            r = response.json()

            #rr = json.loads(r)
            print(r)

            if response.status_code == 200:
                print('Request good!')
        
                data = {
                    "result" :r['success'],
                    "message":r['message'],
                    "status":r['status'],
                    "time":r['ts'],
                    "pk":r['pk']
                }
                if data["result"] is True:
                    print('Success!')
                    print(data["message"])
                    subject = 'Payment confirmation'
                    from_email = 'nightormare@gmail.com'
                    to_email = pay.email
                    recipient = 'sd@sd.com'
                    message = render_to_string('payment/order_email.html',{
                        'pay': pay,
                        'cart': cart,
                        'total': total,
                        'fname': pay.firstname,
                        'lname': pay.lastname
                    })
                    
                    try:
                        send_mail(subject=subject, message=message, from_email=from_email,recipient_list=pay.email)
                        #recipient_list=['dr@dr.com']
                    except BadHeaderError:
                        return HttpResponse('Invalid header found.')
                    return render(request, 'payment/mtn.html', data)
                else:
                    print(data["message"])
                    print(data["status"])
                    #return render(request, 'payment/spe_error.html', data)
        
                return render(request, 'payment/bitcn.html', data)
            else:
                print('Error')
                return render(request, 'payment/error.html')
            
    else:
            paymentForm = PaymentForm()
            
    return render(request, 'payment/orange.html', {'form': paymentForm})
    
    '''
    url = 'https://mesomb.hachther.com/api/v1.0/payment/online/'
        
    headers = {
    "X-MeSomb-Application": "235257865110163d529d8e96e3010886cf29543f",
    "version": "v1.0",
    "Accept": "application/json"
    }

    data = {
    "service": "ORANGE",
    "amount": pay.phone,
    "payer": "237400001019",
    "reference": 'dream',
    "fees": 'true',
    "conversion": 'false',
    "currency": "XAF",
    "country": "CM",
    "message": "string",
    "redirect": "http://127.0.0.1:8000/payment/",
    "customer": {
        "email": "user@example.com",
        "phone": "string",
        "town": "string",
        "region": "string",
        "country": "string",
        "first_name": "string",
        "last_name": "string",
        "address": "string"
    },
    
    }
    response = requests.post(url, json=data, headers=headers)

    r = response.json()

    #rr = json.loads(r)
    print(r)

    if response.status_code == 200:
        print('Success!')
        
        data = {
            "result" :r['success'],
            "message":r['message'],
            "status":r['status']
        }
        if data["result"] == True:
            print('Success!')
            print(data["message"])
        else:
            print(data["message"])
            print(data["status"])
        
        return render(request, 'payment/mtn.html', data)
    else:
        print('Error')
        return redirect('../../account/dashboard/')
        
    '''