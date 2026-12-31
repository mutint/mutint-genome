from django.urls import re_path
from mutint_common.guard_registry import costly

from mutint_genome import views

# Mounted at ^genome/ (apps.py). One route; the sidebar's entry reverses its name.
urlpatterns = [
    re_path(r'^$', costly(views.genome), name='genome'),
]
