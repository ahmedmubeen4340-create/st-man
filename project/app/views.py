from django.shortcuts import render,get_object_or_404,redirect

# Create your views here.
def welcome(request):
    return render(request,"welcome.html")

def hello(request):
    return render(request,"hello.html")

def home(request):
    return render(request,"home.html")
def about(request):
    return render(request,"about.html")
def student(request):
    data={"name":"kiran","rollno":"102","course":"Btech","branch":"cse"}
    return render(request,"student.html",data)


from app.models import Student

def student_list(request):
    student_details=Student.objects.all()
    return render(request,"student_li.html",{"student_details": student_details})




def single(request,id):
    single_record=get_object_or_404(Student,id=id)
    return render(request,"single.html",{"single_record":single_record})

from app.forms import StudentForm
from django.contrib import messages

def add_students(request):
    if request.method=='POST':
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"student details added succesfully")
            return redirect('get_list')
            
        else:
            messages.error(request,"something went wrong")
    else:
         form=StudentForm()
    return render(request,'add_student.html',{'form':form})
            
            
def edit_details(request,id):
    student=get_object_or_404(Student,id=id)
    if request.method=="POST":
         form=StudentForm(request.POST,instance=student)
         if form.is_valid():
             form.save()
             messages.success(request,"edited succesfully")
             return redirect('get_list')
         else:
            messages.error(request,"something went wrong")
    else:
        
           form=StudentForm(instance=student)  
    
    
    return render(request,"edit.html",{"form":form}) 


def delete_details(request,id):
    student=get_object_or_404(Student,id=id)
    if request.method=='POST':
        student.delete()
        messages.success(request,'deleted successfully')
    else:
        messages.error(request,"something went wrong")
    return render(request,'delete.html',{'student':student}) 


def welcomepage(request):
    return render(request,"welcome1.html")
   