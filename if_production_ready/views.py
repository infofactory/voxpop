import os
from django.conf import settings
from django.http import HttpResponse, Http404
from .utils import is_test_domain


def robots(request):
    if not settings.PRODUCTION_READY or is_test_domain(request):
        return HttpResponse("User-agent: *\nDisallow: /", content_type="text/plain")
    # If file exists, serve it
    robots_file = os.path.join(settings.BASE_DIR, "robots.txt")
    if os.path.isfile(robots_file):
        return HttpResponse(open(robots_file).read(), content_type="text/plain")
    # Otherwise, serve a 404
    raise Http404("No robots.txt found")
