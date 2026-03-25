from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home,name='home'),
    path('create/', views.create, name = 'create'),
    path('students/', views.Student_list.as_view(), name='students'),
    path('update/<int:id>/', views.update_student, name='update'),
    path('delete/<int:id>/', views.delet_student, name='delete'),
    path('singup/', views.signup, name='signup'),
    path('login/', views.user_login, name = 'user_login'),
    path('logout/', views.user_logout, name = 'user_logout')
    
]
