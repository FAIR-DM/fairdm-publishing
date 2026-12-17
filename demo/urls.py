"""URLs of the demo portal: FairDM's own, and an overview of what the add-on adds."""

from django.urls import path
from fairdm.conf.urls import urlpatterns as fairdm_urlpatterns

from .views import DemoOverviewView

urlpatterns = [
    path("demo/", DemoOverviewView.as_view(), name="demo-overview"),
    *fairdm_urlpatterns,
]
