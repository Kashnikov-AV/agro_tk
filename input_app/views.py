from django.shortcuts import render
from django.views.generic import TemplateView, CreateView, ListView, DetailView
from django.shortcuts import render, get_object_or_404, redirect, HttpResponseRedirect
from .models import Tk, Valve, Record, Block
from .forms import RecordForm
from django.urls import reverse_lazy

# Create your views here.
class TkListView(ListView):
    template_name = 'input_app/index.html'
    model = Tk


class BlockListView(ListView):
    template_name = 'input_app/block_list.html'
    model = Block

    def get_queryset(self):
        return Block.objects.filter(tk__pk=self.kwargs['pk'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        object_list = self.get_queryset()
        context['object_list'] = object_list
        context['pk'] = self.kwargs['pk']
        context['tk'] = Tk.objects.get(pk=self.kwargs['pk'])
        return context


class ValveListView(ListView):
    template_name = 'input_app/valve_list.html'
    model = Valve

    def get_queryset(self):
        return Valve.objects.filter(block__tk=self.kwargs['pk'], block__key=self.kwargs['block'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        object_list = self.get_queryset()
        context['object_list'] = object_list
        context['pk'] = self.kwargs['pk']
        context['block_'] = self.kwargs['block']
        context['tk'] = Tk.objects.get(pk=self.kwargs['pk'])
        return context


class RecordCreateView(CreateView):
    template_name = 'input_app/record_create.html'
    model = Record
    form_class = RecordForm
    success_url = reverse_lazy('tk-list')

    def form_valid(self, form):
        """If the form is valid, save the associated model."""
        self.object = form.save(commit=False)
        self.object.valve = Valve.objects.get(key=self.kwargs['valve'],
                                    block__key=self.kwargs['block'],
                                    block__tk=self.kwargs['pk'])
        self.object.save()
        return super().form_valid(form)

    def get_context_data(self, *args, **kwargs):
        context = super(RecordCreateView, self).get_context_data(*args, **kwargs)
        context['pk'] = self.kwargs['pk']
        context['block_'] = self.kwargs['block']
        context['valve'] = self.kwargs['valve']
        context['tk'] = Tk.objects.get(pk=self.kwargs['pk'])
        return context


class RecordListView(ListView):
    model = Record
    template_name = 'input_app/record_list.html'


