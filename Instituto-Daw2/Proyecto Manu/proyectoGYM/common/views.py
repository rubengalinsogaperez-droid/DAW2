from django.shortcuts import render
from django.views.generic import TemplateView
#UD5.2.a
from django.contrib.auth.mixins import LoginRequiredMixin




# Importante si no pones LoginRequiredMixin primero no te coje la autentificacion
class HomeView(LoginRequiredMixin, TemplateView):
    template_name = 'home.html'

#UD5.2.a
class PanelView(LoginRequiredMixin, TemplateView):
    template_name = 'panel.html'

