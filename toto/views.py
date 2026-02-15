from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import Task

def addTask(request):
    task=request.POST["task"]
    Task.objects.create(task=task)
    return redirect('home')

def completed(request,pk):
    task=get_object_or_404(Task,pk=pk)
    task.iscompleted=True
    task.save()
    return redirect('home')


def notcompleted(request,pk):
    task=get_object_or_404(Task,pk=pk)
    task.iscompleted=False
    task.save()
    return redirect('home')

def editTask(request,pk):
    gettask=get_object_or_404(Task,pk=pk)
    if request.method=='POST':
        task=request.POST['task']
        gettask.task=task
        gettask.save()
        return redirect('home')
    else:
        context={
            'gettask':gettask,
        }
        return render(request,'edittask.html',context)
    
def deletetask(request,pk):
    task=get_object_or_404(Task,pk=pk)
    task.delete()
    return redirect('home')
