"""Navigation menu items for the Nautobot UI plugin (Nautobot 3.x)."""

from nautobot.apps.ui import NavMenuGroup, NavMenuItem, NavMenuTab

menu_items = (
    NavMenuTab(
        name="Apps",
        groups=[
            NavMenuGroup(
                name="Nautobot UI",
                items=[
                    NavMenuItem(
                        link="plugins:nautobot_ui_plugin:topology",
                        name="Topology Viewer",
                        permissions=["dcim.view_device"],
                        buttons=[],
                    ),
                ],
            ),
        ],
    ),
)
