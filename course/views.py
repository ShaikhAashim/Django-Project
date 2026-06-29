from django.shortcuts import render,redirect
from .models import Course
from .forms import courseform
# Create your views here.
def home(request):
    course=Course.objects.all()
    return render(request,"home.html",{'courses':course})


def course_add(request):
    if request.method=='POST':
        form=courseform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    
    else:
        form=courseform()

    return render(request,'course_add.html',{'form':form})

def course_update(request,id):
    course=Course.objects.get(id=id)

    if request.method=='POST':
        form=courseform(request.POST,instance=course)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form=courseform(instance=course)

    return render(request,'course_update.html',{'form':form})
def course_detail(request,id):
    form=Course.objects.get(id=id)
    return render(request,'course_details.html',{'course':form})
    
def course_delete(request,id):
    course=Course.objects.get(id=id) 
    course.delete()
    return redirect('/')
