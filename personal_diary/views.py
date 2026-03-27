from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse, reverse_lazy
from django.views import View
from django.views.generic import ListView,CreateView,UpdateView,DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin

from personal_diary.forms import EntryForm
from personal_diary.models import Entry

# Create your views here.
class EntryListView(LoginRequiredMixin,ListView):
    model = Entry
    template_name = "entry_list.html"
    context_object_name = "entries"

    def get_queryset(self):
        return Entry.objects.filter(author=self.request.user).order_by("-created_at")
    
class EntryCreateView(LoginRequiredMixin,CreateView):
    model = Entry
    template_name = "entry_create.html"
    form_class = EntryForm

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse("entry-list")
    
class EntryUpdateView(LoginRequiredMixin,UpdateView):
    model = Entry
    template_name = "entry_create.html"
    form_class = EntryForm
    success_url = reverse_lazy("entry-list")

    def get_queryset(self):
        return Entry.objects.filter(author=self.request.user)

class EntryDeleteView(LoginRequiredMixin,DeleteView):
    model = Entry
    template_name = "delete_confirm.html"
    context_object_name = "entry"
    success_url = reverse_lazy("entry-list")

    def get_queryset(self):
        return Entry.objects.filter(author=self.request.user)



    
    