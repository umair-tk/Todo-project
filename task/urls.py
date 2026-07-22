from django.urls import path
from .views import Home,ToggleTaskView,add_task,All_task,Delete_task,Signin,CustomLoginView,logout_View


urlpatterns = [
    path("", Home.as_view(), name='home'),
    path('all/', All_task.as_view(), name='all_task'),
    path('toggle/', ToggleTaskView.as_view(), name='comp'),
    path("add/",add_task.as_view(),name="add"),
    path('delete/<int:pk>/', Delete_task.as_view(), name='delete'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('register/', Signin.as_view(), name='register'),
    path('logout/', logout_View.as_view(), name='logout'),
]