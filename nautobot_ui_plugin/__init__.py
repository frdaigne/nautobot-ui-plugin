"""Nautobot UI Plugin - topology visualization app for Nautobot 3.x."""

from importlib import metadata

from nautobot.apps.config import NautobotAppConfig

__version__ = metadata.version(__name__)


class NautobotUIConfig(NautobotAppConfig):
    """App configuration for the Nautobot UI (topology viewer) plugin."""

    name = "nautobot_ui_plugin"
    verbose_name = "Nautobot UI"
    description = "A topology visualization plugin for Nautobot powered by the NeXt UI Toolkit."
    version = __version__
    author = "Gesellschaft fuer wissenschaftliche Datenverarbeitung mbH Goettingen"
    author_email = "netzadmin@gwdg.de"
    base_url = "nautobot-ui"
    # Compatible only with Nautobot 3.x
    min_version = "3.0.0"
    max_version = "3.9999"
    required_settings = []
    default_settings = {}


config = NautobotUIConfig
