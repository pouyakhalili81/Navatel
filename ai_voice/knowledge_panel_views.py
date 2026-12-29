from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden


@login_required(login_url="/admin/login/")
def knowledge_panel(request):
    if not request.user.is_staff:
        return HttpResponseForbidden("شما اجازه دسترسی به این بخش را ندارید.")

    return render(
        request,
        "ai_voice/knowledge_panel.html"
    )