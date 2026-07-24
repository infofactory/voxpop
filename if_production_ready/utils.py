from django.http import HttpRequest

TEST_DOMAINS = [
    "localhost",
    ".trapoco.online",
    ".applikuapp.com",
    ".test",
]


def is_test_domain(request: HttpRequest):
    current_domain = request.get_host()
    if ':' in current_domain:
        current_domain = current_domain.split(':')[0]
    return any(current_domain.endswith(domain) for domain in TEST_DOMAINS)
