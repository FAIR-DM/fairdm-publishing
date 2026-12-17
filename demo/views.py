"""Views of the demo portal."""

from mvp.views import MVPTemplateView


class DemoOverviewView(MVPTemplateView):
    """List what fairdm_publishing adds to the portal, with a link to each feature's page.

    The links sit in the page's own button bar, which is ``page_actions``. A feature that
    arrives in the add-on appends a button there, so a reader of the demo can reach it.
    """

    template_name = "demo/overview.html"
    page_title = "fairdm-publishing demo"
    page_lead = "A FairDM portal with the publishing add-on installed."
    # One button per feature, each a dict passed to ``c-button``: ``text`` and ``href``.
    page_actions: list = []
