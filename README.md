# Nautobot UI Plugin

A topology visualization app for **Nautobot 3.x**, powered by the [NeXt UI](https://developer.cisco.com/site/neXt/) Toolkit.
Forked from [gwdg-netz/nautobot-ui-plugin](https://gitlab-ce.gwdg.de/gwdg-netz/nautobot-plugins/nautobot-ui-plugin) (itself based on [nextbox-ui-plugin](https://github.com/iDebugAll/nextbox-ui-plugin)) and migrated to the Nautobot 3.0 app framework.

## Compatibility

| Plugin | Nautobot | Python |
|--------|----------|--------|
| 2.0.x  | >=3.0,<4 | 3.10 – 3.13 |

For Nautobot 2.x use the upstream 1.0.0 release instead.

## What changed for Nautobot 3.0

- `PluginConfig` → `NautobotAppConfig`; removed deprecated `caching_config`.
- `PluginTemplateExtension` → `TemplateExtension` (`nautobot.apps.ui`).
- All `nautobot.core.*` imports moved to the public `nautobot.apps.*` API.
- Templates ported from Bootstrap 3/4 to **Bootstrap 5.3** (cards, `data-bs-*`, `float-*`, `btn-close`).
- `setup.py`/`pyproject.toml` pin `nautobot>=3.0,<4` and Python 3.10–3.13.
- Fixed nav permission `dcim.view_devices` → `dcim.view_device`.

## Installation (Container Station / Docker)

The QNAP runs Nautobot as a Container Station application (docker-compose style) with a mounted config volume.

1. Make the package available to the `nautobot` and `nautobot-worker` containers. Easiest path: add it to the image build.

   `Dockerfile` (extending the official image):
   ```dockerfile
   FROM ghcr.io/nautobot/nautobot:3.0-py3.12
   RUN pip install --no-cache-dir nautobot-ui-plugin @ git+https://github.com/francis-daigneault/nautobot-ui-plugin.git@main
   ```
   Or, if you build from a `local_requirements.txt`, add the line:
   ```
   nautobot-ui-plugin @ git+https://github.com/francis-daigneault/nautobot-ui-plugin.git@main
   ```

2. Enable the app in the Nautobot config (the mounted `nautobot_config.py` volume):
   ```python
   PLUGINS = ["nautobot_ui_plugin"]

   # Optional overrides:
   # PLUGINS_CONFIG = {
   #     "nautobot_ui_plugin": {
   #         "DISPLAY_UNCONNECTED": True,
   #         "INITIAL_LAYOUT": "auto",  # vertical | horizontal | auto
   #     }
   # }
   ```

3. Rebuild and restart the stack, then run migrations and collect static inside the container:
   ```bash
   docker compose build
   docker compose up -d
   docker compose exec nautobot nautobot-server migrate
   docker compose exec nautobot nautobot-server collectstatic --no-input
   docker compose restart nautobot nautobot-worker
   ```

> If you prefer not to rebuild the image, install at runtime in the running container
> (`docker compose exec nautobot pip install git+https://github.com/francis-daigneault/nautobot-ui-plugin.git`),
> but this is lost on container recreation — the image/`local_requirements.txt` route is persistent.

## Usage

- **Apps → Nautobot UI → Topology Viewer** — pick Locations / Devices / VLANs to render a topology.
- A **Topology** button is also added to each Location detail page (opens an in-page modal).

### Required user permissions
- `dcim | location | view`
- `dcim | device | view`
- `dcim | cable | view`

## Configuration reference

`PLUGINS_CONFIG["nautobot_ui_plugin"]` supports: `layers_sort_order`, `icon_model_map`,
`icon_role_map`, `undisplayed_role_ids`, `undisplayed_device_tags`,
`select_layers_list_include_device_tags`, `select_layers_list_exclude_device_tags`,
`DISPLAY_PASSIVE_DEVICES`, `DISPLAY_LOGICAL_MULTICABLE_LINKS`, `DISPLAY_UNCONNECTED`,
`INITIAL_LAYOUT`. See `nautobot_ui_plugin/views.py` for defaults.

## License

MIT — see [LICENSE](LICENSE).
