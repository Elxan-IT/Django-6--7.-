from django.http import Http404, HttpResponse
from django.shortcuts import render
from .models import Question
def index(request):
    latest=Question.objects.all()
    return render(request,'polls/index.html',{'latest_question_list':latest})
def detail(request,question_id):
    try: q=Question.objects.get(pk=question_id)
    except Question.DoesNotExist: raise Http404("Tapılmadı")
    return HttpResponse(f"Sual: {q.question_text}")
