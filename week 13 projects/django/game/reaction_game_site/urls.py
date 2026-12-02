from django.http import HttpResponse
from django.urls import include, path


def favicon(request):
    """Return an empty response for browsers that request a site icon."""
    return HttpResponse(status=204)


urlpatterns = [
    path("favicon.ico", favicon, name="favicon"),
    path("", include("reaction_game.urls")),
]
