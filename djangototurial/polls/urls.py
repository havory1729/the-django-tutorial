from django.urls import path

from . import views

app_name = "polls"

# <converter:pattern_name>
# eg: <int:question_id>

# Generic views, config, DetailView error needs pk or slug

# urlpatterns = [
#    path("", views.IndexView.as_view(), name="index"),
#    path("<int:question_id>/", views.DetailView.as_view(), name="detail"),
#    path("<int:question_id>/results/", views.ResultsView.as_view(), name="results"),
#    path("<int:question_id>/vote/", views.vote, name="vote"),
# ]

urlpatterns = [
    path("", views.index, name="index"),
    path("<int:question_id>/", views.detail, name="detail"),
    path("<int:question_id>/results/", views.results, name="results"),
    path("<int:question_id>/vote/", views.vote, name="vote"),
]
