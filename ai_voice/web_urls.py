from django.urls import path
from .views import ai_dashboard
from .knowledge_panel_views import knowledge_panel


urlpatterns = [
    path("", ai_dashboard, name="ai_dashboard"),

    path(
        "knowledge/",
        knowledge_panel,
        name="knowledge_panel"
    ),
]