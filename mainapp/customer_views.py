from django.views.generic.base import View
from django.shortcuts import render
from django.views.generic import TemplateView
from django.contrib.auth.models import User
from mainapp.models import feedbk

class Uhome_page(TemplateView):
    template_name="customer/index.html"

class feedbck(TemplateView):
    template_name="customer/add_feed.html"

    def post(self, request, *arg, **kwargs):
        user = User.objects.get(pk=self.request.user.id)
        feedbacks = request.POST['feedbacks']

        feed = feedbk()
        feed.user = user
        feed.feedbacks = feedbacks
        feed.save()    

        return render(request, 'customer/index.html', {'message': "Your feedback has been successfully noted"})


