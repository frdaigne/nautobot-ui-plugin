# Changelog

## 2.0.0
- Migrated to the Nautobot 3.0 app framework (compatible with Nautobot 3.x, Python 3.10–3.13).
- `NautobotAppConfig` instead of removed `PluginConfig`; dropped `caching_config`.
- `TemplateExtension` instead of removed `PluginTemplateExtension`.
- Public `nautobot.apps.*` imports throughout.
- Templates ported to Bootstrap 5.3.
- `pyproject.toml` added; dependency pinned to `nautobot>=3.0,<4`.
- Fixed nav permission `dcim.view_devices` → `dcim.view_device`.

## 1.0.0 (upstream)
- Last release tested with Nautobot 2.0.0.
