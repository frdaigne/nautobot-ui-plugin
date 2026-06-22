"""Template extensions for the Nautobot UI plugin (Nautobot 3.x)."""

from nautobot.apps.ui import TemplateExtension


class LocationTopologyButtons(TemplateExtension):
    """Extend the DCIM Location detail view with a Topology button."""

    model = "dcim.location"

    def buttons(self):
        return self.render("nautobot_ui_plugin/location_topo_button.html")


# Subclasses must be packaged into an iterable named ``template_extensions``.
template_extensions = [LocationTopologyButtons]
