from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import HorseTour
from .forms import HorseTourForm


class TourListView(ListView):
    model = HorseTour
    template_name = 'horse_tours/tour_list.html'
    context_object_name = 'tours'
    paginate_by = 6

    def get_queryset(self):
        queryset = super().get_queryset()
        difficulty = self.request.GET.get('difficulty')
        available = self.request.GET.get('available')
        if difficulty:
            queryset = queryset.filter(difficulty=difficulty)
        if available == '1':
            queryset = queryset.filter(is_available=True)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_count'] = HorseTour.objects.count()
        context['available_count'] = HorseTour.objects.filter(is_available=True).count()
        return context


class TourDetailView(DetailView):
    model = HorseTour
    template_name = 'horse_tours/tour_detail.html'
    context_object_name = 'tour'


class TourCreateView(CreateView):
    model = HorseTour
    form_class = HorseTourForm
    template_name = 'horse_tours/tour_form.html'
    success_url = reverse_lazy('horse_tours:tour_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['action'] = 'Создать тур'
        context['btn_label'] = 'Создать'
        context['page_title'] = 'Новый конный тур'
        return context

    def form_valid(self, form):
        messages.success(self.request, f'✅ Тур «{form.instance.title}» успешно создан!')
        return super().form_valid(form)


class TourUpdateView(UpdateView):
    model = HorseTour
    form_class = HorseTourForm
    template_name = 'horse_tours/tour_form.html'
    success_url = reverse_lazy('horse_tours:tour_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['action'] = 'Редактировать тур'
        context['btn_label'] = 'Сохранить изменения'
        context['page_title'] = f'Редактирование: {self.object.title}'
        return context

    def form_valid(self, form):
        messages.success(self.request, f'✏️ Тур «{form.instance.title}» успешно обновлён!')
        return super().form_valid(form)


class TourDeleteView(DeleteView):
    model = HorseTour
    template_name = 'horse_tours/tour_confirm_delete.html'
    success_url = reverse_lazy('horse_tours:tour_list')
    context_object_name = 'tour'

    def form_valid(self, form):
        messages.success(self.request, f'🗑️ Тур «{self.object.title}» удалён.')
        return super().form_valid(form)
