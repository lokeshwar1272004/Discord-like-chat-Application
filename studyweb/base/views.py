from django.shortcuts import render,redirect
from .models import Room,Topic,Message,User
from django.http import HttpResponse
from .form import RoomForm,UserForm,MyUserForm
from django.db.models import Q
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required 



# Create your views here.

#rooms=[ 
 #   {'id':1,'name':'python'},
 #   {'id':2,'name':'sql'},
  #  {'id':1,'name':'dsa'}
#]

def loginPage(request):
    page='login'
    if request.user.is_authenticated:
        return redirect('home')
    if request.method=='POST':
        email=request.POST.get('email').lower()
        password=request.POST.get('password')
        try: 
            user=User.objects.get(email=email,password=password) 
        except: 
            messages.error(request, 'User does not exist')
        user=authenticate(request,email=email,password=password)
        if user is not None:
            login(request,user)
            return redirect('home')
        else:
            messages.error(request,'username or password are not exit please check ')
    context={'page':page}
    return render(request,'base/login_register.html',context)


@login_required(login_url='login')

def logout_page(request):
    logout(request)
    return redirect('home')


@login_required(login_url='login')

def home(request):
    q=request.GET.get('q') if request.GET.get('q')!=None else ''
    rooms=Room.objects.filter(
        Q(topic__name__icontains=q) |
        Q(description__icontains=q) |
        Q(name__icontains=q))
                              
    topics=Topic.objects.all()[0:5]
    room_count=rooms.count()
    message=Message.objects.filter(Q(room__topic__name__icontains=q))


    context={'rooms':rooms,'topics':topics,'room_count':room_count,'message':message}
    return render(request, 'base/home.html',context)



@login_required(login_url='login')

def room(request,pk):
    rooms=Room.objects.get(id=pk)
    room_messages=rooms.message_set.all().order_by('-created')
    participants=rooms.participants.all()
    if request.method=='POST':
        messages_box=Message.objects.create(
        user=request.user,
        room=rooms,
        body=request.POST.get('body')
        )
        rooms.participants.add(request.user)
        return redirect('room',pk=rooms.id)
   
    context={'room':rooms,'room_messages':room_messages,'participants':participants}
    return render(request, 'base/room.html',context)


def register_page(request):
    form=MyUserForm()
    if request.method=='POST':
        form=MyUserForm(request.POST)
        if form.is_valid():
            user=form.save(commit=False)
            user.username=user.username.lower()
            user.save()
            login(request,user)
            return redirect('home')
        else:
            print(form.errors)
            messages.error(request,"see something  worng try again")
    
    context={'form':form}
    return render(request,'base/login_register.html',context)


@login_required(login_url='login')
def create_room(request):
    topics=Topic.objects.all()
    form=RoomForm()
    
    if request.method=='POST':
        topic_name=request.POST.get('topic')
        topic,created=Topic.objects.get_or_create(name=topic_name)

        Room.objects.create(
            host=request.user,
            topic=topic,
            name=request.POST.get('name'),
            description=request.POST.get('description')
        )
        return redirect('home')
    
    
    context={'form':form,'topics':topics}
    return render(request,'base/room_form.html',context)


    #     form=RoomForm(request.POST)
    #     if form.is_valid():
    #         rooms=form.save(commit=False)
    #         rooms.host=request.user
    #         rooms.save()
           



@login_required(login_url='login')
def update_room(request,pk):
    room=Room.objects.get(id=pk)
    form=RoomForm(instance=room)
    topics=Topic.objects.all()
    
    if request.method=='POST':
        #form=RoomForm(request.POST,instance=room)
        # if form.is_valid():
        #     form.save()
        #     return redirect('home')
        topic_name=request.POST.get('topic')
        topic,created=Topic.objects.get_or_create(name=topic_name)
        room.topic=topic
        room.name=request.POST.get('name')
        room.description=request.POST.get('description')
        room.save()
        return redirect('home')
    context={'form':form,'topics':topics,"room":room}
    return render(request,'base/room_form.html',context)


@login_required(login_url='login')
def delete_room(request,pk):
    room=Room.objects.get(id=pk)
    if request.method=='POST':
        print(request.method)
        room.delete()
        return redirect('home')
    return render(request,'base/delete.html',{'obj':room})

@login_required
def delete_message(request,pk):
    message=Message.objects.get(id=pk)
    if request.user!=message.user:
        return HttpResponse('its not you')
    if request.method=='POST':
        message.delete()
        return redirect('home')
    return render(request,'base/delete.html',{'obj':message})
@login_required(login_url='login')


def profile_box(request,pk):
    user=User.objects.get(id=pk)
    rooms=user.room_set.all()
    message=user.message_set.all()
    topic=Topic.objects.all()
    context={'user':user,'rooms':rooms,'message':message,'topics':topic}
    return render(request,'base/profile.html',context)

def user_edit(request):
    user=request.user
    form=UserForm(instance=user)
    if request.method=='POST':
        form =UserForm(request.POST, request.FILES, instance=user)
        if form.is_valid():
            form.save()
            return redirect('profile',pk=user.id)

    return render(request,'base/user_edit.html',{'form':form})


def topic_mobile(request):
    q=request.GET.get('q') if request.GET.get('q')!=None else ''
    topics=Topic.objects.filter(Q(name__icontains=q))
    return render(request,'base/topics_mobile.html' ,{'topics':topics})

def activity_mobile(request):
    message=Message.objects.all()
    return render(request,'base/activity_mobile.html',{'message':message})