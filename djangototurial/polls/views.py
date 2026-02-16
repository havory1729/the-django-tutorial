from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.template import loader

from .models import Question

"""
Poll app will have:

Question “index” page – displays the latest few questions.

Question “detail” page – displays a question text, with no results but with a form to vote.

Question “results” page – displays results for a particular question.

Vote action – handles voting for a particular choice in a particular question.
"""


def index(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    template = loader.get_template("polls/index.html")
    # output = ", ".join([q.question_text for q in latest_questions_list])
    context = {"latest_question_list": latest_question_list}
    return HttpResponse(template.render(context, request))


# or


def index2(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    context = {"latest_question_list": latest_question_list}
    return render(request, "polls/index.html", context)


# "%s" is old pythong formatting place holder for %question_id
def detail(request, question_id):
    try:
        question = Question.objects.get(pk=question_id)
    except:
        raise Http404("Question does not exist")

    context = {"question": question}
    return render(request, "polls/details.html", context)


def details2(request, question_id):
    question = Question.objects.get(pk=question_id)
    template = loader.get_template("polls/details.index")
    context = {"question": question}
    return HttpResponse(template.render(context, request))


def results(request, question_id):
    response = "You are looking at the results of question %s."
    return HttpResponse(response % question_id)


def vote(request, question_id):
    return HttpResponse("You are voting on question %s." % question_id)
