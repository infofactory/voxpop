from django.conf import settings
from wagtail import hooks
from wagtail.admin.ui.components import Component
from .utils import is_test_domain

from django.utils.safestring import mark_safe


class NotProductionReadyPanel(Component):
    order = 0

    def render_html(self, parent_context):
        if settings.PRODUCTION_READY or is_test_domain(parent_context['request']):
            return ""
        return mark_safe("""
        <section class="panel">
            <div class="help-block help-critical">
                <svg class="icon icon-warning icon" aria-hidden="true"><use href="#icon-warning"></use></svg>
                <p style="font-size: 1.2rem; margin: 0;"><b>Sito non in produzione!</b></p>
                <p style="margin-top: 1rem;">
                    Attualmente il sito non è indicizzabile!<br>
                    Imposta <code style="margin:0;">PRODUCTION_READY=True</code> nel file <code>.env</code> per abilitare il sito.
                </p>
            </div>
        </section>
        """)


@hooks.register('construct_homepage_panels')
def check_not_production_ready(request, panels):
    panels.append(NotProductionReadyPanel())
