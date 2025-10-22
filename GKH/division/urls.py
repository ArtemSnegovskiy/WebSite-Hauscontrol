from django.urls import path
from django.contrib import admin
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.HomeView.as_view(), name='home'),
    path('company/', views.CompanyView.as_view(), name='company'),
    path('paypage/', views.PayPageView.as_view(), name='paypage'),
    path('zayavka/', views.ZayavkaView.as_view(), name='zayavka'),
    path('contacts/', views.ContactsView.as_view(), name='contacts'),
    path('my-requests/', views.UserRequestsView.as_view(), name='user_requests'),
    path('my-payments/', views.UserPaymentsView.as_view(), name='user_payments'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = 'division.views.handler404'
handler500 = 'division.views.handler500'