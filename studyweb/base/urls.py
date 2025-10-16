from django.urls import path
from . import views

urlpatterns = [
    path('',views.home, name='home'),
    path('room/<str:pk>/',views.room, name='room'),
    path('create_room/',views.create_room, name='create_room'),
    path('update_room/<str:pk>/',views.update_room,name='update_room'),
    path('delete_room/<str:pk>/',views.delete_room,name='delete_room'),
    path('delete_messge/<str:pk>',views.delete_message,name='delete_message'),
    path('login/',views.loginPage,name='login'),
    path('logout/',views.logout_page,name='logout'),
    path('register/',views.register_page,name='register'),
    path('profile/<str:pk>/',views.profile_box,name='profile'),
    path('user_edit/',views.user_edit,name='user_edit'),
    path('topics_mobile/',views.topic_mobile,name='topics_mobile'),
    path('activity_mobile/',views.activity_mobile,name='activity_mobile')
]