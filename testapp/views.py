from django.shortcuts import render
# Create your views here.
def home_page_view(request):
    return render(request,'testapp/home.html')

from django.contrib.auth.decorators import login_required
@login_required
def java_page_view(request):
    return render(request,'testapp/javaexams.html')
@login_required
def python_page_view(request):
    return render(request,'testapp/pythonexams.html')
@login_required
def aptitude_page_view(request):
    return render(request,'testapp/aptitudeexams.html')

def logout_view(request):
    return render(request,'testapp/logout.html')

from testapp.forms import SignUpForm
from django.http import HttpResponseRedirect
def signup_view(request):
    form = SignUpForm()
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        user = form.save()
        user.set_password(user.password)#to has password
        user.save()
        return HttpResponseRedirect('/accounts/login')
    return render(request,'testapp/signup.html',{'form':form})




from django.contrib.auth.decorators import login_required

@login_required
def java_core_view(request):
    score = None
    if request.method == "POST":
        answers = {
            'q1': 'a', 'q2': 'b', 'q3': 'a', 'q4': 'c', 'q5': 'c',
            'q6': 'a', 'q7': 'b', 'q8': 'b', 'q9': 'b', 'q10': 'a'
        }
        score = sum(1 for k, v in answers.items() if request.POST.get(k) == v)
    return render(request, 'testapp/java_core.html', {'score': score})
@login_required
@login_required
def java_oops_view(request):
    score = None
    if request.method == "POST":
        answers = {
            'q1': 'b',
            'q2': 'b',
            'q3': 'b',
            'q4': 'a',
            'q5': 'a',
            'q6': 'b',
            'q7': 'c',
            'q8': 'a',
            'q9': 'b',
            'q10': 'a',
        }
        score = sum(1 for k, v in answers.items() if request.POST.get(k) == v)
    return render(request, 'testapp/java_oops.html', {'score': score})

@login_required
def java_collections_view(request):
    score = None
    if request.method == "POST":
        answers = {
            'q1': 'b', 'q2': 'b', 'q3': 'a', 'q4': 'a', 'q5': 'a',
            'q6': 'a', 'q7': 'b', 'q8': 'b', 'q9': 'a', 'q10': 'a'
        }
        score = sum(1 for k, v in answers.items() if request.POST.get(k) == v)
    return render(request, 'testapp/java_collections.html', {'score': score})
@login_required
@login_required
def java_exception_view(request):
    score = None
    if request.method == "POST":
        score = 0
        answers = {
            'q1': 'c',
            'q2': 'c',
            'q3': 'a',
            'q4': 'b',
            'q5': 'a',
            'q6': 'a',
            'q7': 'a',
            'q8': 'a',
            'q9': 'a',
            'q10': 'b',
        }

        for key, value in answers.items():
            if request.POST.get(key) == value:
                score += 1

    return render(request, 'testapp/java_exception.html', {'score': score})

@login_required
def python_core_view(request):
    score = None
    if request.method=="POST":
        answers = {'q1':'a','q2':'b','q3':'a','q4':'a','q5':'a','q6':'b','q7':'b','q8':'b','q9':'b','q10':'a'}
        score = sum(1 for k,v in answers.items() if request.POST.get(k)==v)
    return render(request,'testapp/python_core.html',{'score':score})


@login_required
def python_oops_view(request):
    score = None
    if request.method == "POST":
        answers = {
            'q1':'a','q2':'a','q3':'a','q4':'a','q5':'c',
            'q6':'a','q7':'b','q8':'a','q9':'a','q10':'a'
        }
        score = sum(1 for k,v in answers.items() if request.POST.get(k) == v)
    return render(request, 'testapp/python_oops.html', {'score': score})

@login_required
def python_modules_view(request):
    score = None
    if request.method=="POST":
        answers = {'q1':'a','q2':'a','q3':'b','q4':'a','q5':'a','q6':'a','q7':'a','q8':'b','q9':'a','q10':'a'}
        score = sum(1 for k,v in answers.items() if request.POST.get(k)==v)
    return render(request,'testapp/python_modules.html',{'score':score})

@login_required
def python_exception_view(request):
    score = None
    if request.method=="POST":
        answers = {'q1':'b','q2':'c','q3':'b','q4':'a','q5':'b','q6':'c','q7':'a','q8':'b','q9':'c','q10':'a'}
        score = sum(1 for k,v in answers.items() if request.POST.get(k)==v)
    return render(request,'testapp/python_ds.html',{'score':score})

@login_required
def aptitude_core_view(request):
    score = None
    if request.method == "POST":
        answers = {
            'q1':'b','q2':'b','q3':'b','q4':'b','q5':'b',
            'q6':'a','q7':'b','q8':'a','q9':'a','q10':'a'
        }
        score = sum(1 for k,v in answers.items() if request.POST.get(k) == v)
    return render(request,'testapp/aptitude_core.html',{'score':score})


@login_required
def aptitude_quant_view(request):
    score = None
    if request.method == "POST":
        answers = {
            'q1':'b','q2':'a','q3':'b','q4':'a','q5':'a',
            'q6':'c','q7':'b','q8':'b','q9':'a','q10':'a'
        }
        score = sum(1 for k,v in answers.items() if request.POST.get(k) == v)
    return render(request,'testapp/aptitude_quant.html',{'score':score})


@login_required
def aptitude_reasoning_view(request):
    score = None
    if request.method == "POST":
        answers = {
            'q1':'b','q2':'a','q3':'b','q4':'b','q5':'a',
            'q6':'b','q7':'b','q8':'a','q9':'b','q10':'a'
        }
        score = sum(1 for k,v in answers.items() if request.POST.get(k) == v)
    return render(request,'testapp/aptitude_reasoning.html',{'score':score})



