from django.shortcuts import redirect
from .models import Task
from django.views.generic import TemplateView,CreateView,DeleteView,ListView,View,FormView
from django.urls import reverse_lazy
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView,LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django .contrib.auth import login

class Signin(FormView):
    form_class= UserCreationForm
    template_name="task/signin.html"
    def form_valid(self, form):
        # save user, then log them in immediately
        
        user = form.save()
        login(self.request, user)
        
        return super().form_valid(form)
        
    success_url=reverse_lazy("home")
    
    
class CustomLoginView(LoginView):
    template_name = 'task/login.html'
    redirect_authenticated_user = True   # if already logged in, skip login page
    
class logout_View(LogoutView):
    next_page=reverse_lazy("login")
    
class Home(LoginRequiredMixin,TemplateView):
    template_name="task/home.html"
    # login_url = 'login' 

class All_task(ListView):
    model=Task
    template_name="task/All_task.html"

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)
        
class add_task(CreateView):
    model=Task
    fields=['title']
    template_name="task/create.html"
    success_url=reverse_lazy("home")
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    



class ToggleTaskView(View):
    def post(self, request, *args, **kwargs):
        task_id = self.request.POST.get("id")
        task=Task.objects.get(id=task_id)
        task.completed = not task.completed
        task.save()
        return redirect('all_task')

class  Delete_task(DeleteView):
    model =Task
    template_name = "task/delete.html"
    success_url = reverse_lazy('all_task')
    def get(self, request, *args, **kwargs):
        task=self.get_object()
        if task.user != self.request.user:
            return redirect("home")
        return super().get(request, *args, **kwargs)
 
