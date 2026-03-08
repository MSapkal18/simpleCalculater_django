from django.shortcuts import render

# Create your views here.
def renderPage(req):
    result=''
    num1=float(req.GET.get('num1',0))
    num2=float(req.GET.get('num2',0))
    op=req.GET.get('operation')

    if op=='add':
        result=num1+num2
    elif op=='sub':
        result=num1-num2
    elif op=='mul':
        result=num1*num2
    elif op=='div':
        if num2==0:
            result='cannot divide by zero'
        else:
            result=num1/num2
    return render(req,"calcu.html",{"result":result})
