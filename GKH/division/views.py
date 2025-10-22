from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import TemplateView, ListView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.urls import reverse_lazy
from django.utils import timezone
from .models import ServiceRequest, Payment, ContactMessage, Service
from .forms import ServiceRequestForm, ContactForm, PaymentForm

class HomeView(TemplateView):
    template_name = 'start_page.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['services'] = Service.objects.filter(is_active=True)
        return context

class CompanyView(TemplateView):
    template_name = 'company.html'

class PayPageView(CreateView):
    template_name = 'paypage.html'
    form_class = PaymentForm
    success_url = reverse_lazy('paypage')
    
    def form_valid(self, form):
        messages.success(self.request, 'Платеж успешно обработан!')
        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = self.get_form()
        return context

class ZayavkaView(CreateView):
    template_name = 'zayavka.html'
    form_class = ServiceRequestForm
    success_url = reverse_lazy('zayavka')
    
    def form_valid(self, form):
        messages.success(self.request, 'Заявка успешно создана! Мы свяжемся с вами в ближайшее время.')
        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = self.get_form()
        return context

class ContactsView(CreateView):
    template_name = 'contacts.html'
    form_class = ContactForm
    success_url = reverse_lazy('contacts')
    
    def form_valid(self, form):
        messages.success(self.request, 'Сообщение успешно отправлено!')
        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = self.get_form()
        return context

class UserRequestsView(LoginRequiredMixin, ListView):
    template_name = 'user_requests.html'
    model = ServiceRequest
    context_object_name = 'requests'
    
    def get_queryset(self):
        return ServiceRequest.objects.filter(user=self.request.user).order_by('-created_at')

class UserPaymentsView(LoginRequiredMixin, ListView):
    template_name = 'user_payments.html'
    model = Payment
    context_object_name = 'payments'
    
    def get_queryset(self):
        return Payment.objects.filter(user=self.request.user).order_by('-payment_date')

def handler404(request, exception):
    return render(request, '404.html', status=404)

def handler500(request):
    return render(request, '500.html', status=500)