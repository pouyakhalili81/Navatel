from django.urls import path
from . import knowledge_views

urlpatterns = [
    path("", knowledge_views.knowledge_list, name="knowledge_list"),

    path(
        "<int:doc_id>/",
        knowledge_views.knowledge_detail,
        name="knowledge_detail"
    ),
]