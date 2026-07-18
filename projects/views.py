from django.shortcuts import render
from django.views.generic import CreateView,ListView,DeleteView,UpdateView
from django.urls import reverse_lazy,reverse
from . import models,forms
from django.contrib.auth.mixins import UserPassesTestMixin

class ListProjects(ListView):
    model = models.Project
    template_name = 'list.html'
    paginate_by = 3

    def get_queryset(self):
        query=super().get_queryset()
        where={'user_id':self.request.user}
        q=self.request.GET.get('q',None)
        if q:
            where['title__icontains']=q
        return query.filter(**where)

class CreateProject(CreateView):
    model = models.Project
    form_class = forms.CreateProjectForm
    template_name = 'create_project.html'
    success_url = reverse_lazy('list')
    
    def form_valid(self, form):
        form.instance.user=self.request.user.id
        return super().form_valid(form)

class UpdateProject(UpdateView,UserPassesTestMixin):
    model = models.Project
    form_class = forms.UpdateProjectForm
    template_name = 'update_project.html'

    def test_func(self):
        return self.get_object().user_id==self.request.user.id

    def get_success_url(self):
        return reverse('update_project',args=[self.object.id])

class DeleteProject(DeleteView,UserPassesTestMixin):
    model = models.Project
    template_name = 'delete_project.html'
    success_url = reverse_lazy('list')

    def test_func(self):
        return self.get_object().user_id==self.request.user.id

class CreateTask(CreateView,UserPassesTestMixin):
    model = models.Task
    fields = ['description','project']
    http_method_names = 'post'

    def test_func(self):
        project_id=self.request.POST.get('project','')
        return models.Project.objects.get(pk=project_id).user_id==self.request.user.id

    def get_success_url(self):
        return reverse('update_project',args=[self.object.project.id])

class UpdateTask(UpdateView,UserPassesTestMixin):
    model = models.Task
    fields = ['is_completed']
    http_method_names = 'post'

    def test_func(self):
        return self.get_object().project.user_id==self.request.user.id

    def get_success_url(self):
        return reverse('update_project',args=[self.object.project.id])


class DeleteTask(DeleteView,UserPassesTestMixin):
    model = models.Task
    http_method_names = 'post'

    def test_func(self):
        return self.get_object().project.user_id==self.request.user.id

    def get_success_url(self):
        return reverse('update_project', args=[self.object.project.id])
