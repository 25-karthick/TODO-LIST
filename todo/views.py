from django.shortcuts import render
from toto.models import Task

def home(request):
    task=Task.objects.filter(iscompleted=False)
    print(task)
    completedtask=Task.objects.filter(iscompleted=True)
    context={
        "tasks":task,
        "completedtasks":completedtask,
    }
    return render(request,'home.html',context)