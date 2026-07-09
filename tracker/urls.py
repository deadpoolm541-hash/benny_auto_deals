from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('requirements/', include('requirements.urls')),
    path('', RedirectView.as_view(url='requirements/', permanent=True)),
]
