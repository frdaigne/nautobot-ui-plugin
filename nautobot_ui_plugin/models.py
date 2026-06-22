"""Data models for the Nautobot UI plugin (Nautobot 3.x)."""

from django.db import models
from nautobot.apps.models import BaseModel, RestrictedQuerySet


class NautobotSavedTopology(BaseModel):
    """A user-saved topology view (nodes, links and layout context)."""

    name = models.CharField(max_length=100, blank=True)
    topology = models.JSONField()
    layout_context = models.JSONField(null=True, blank=True)
    created_by = models.ForeignKey(
        to="users.User",
        on_delete=models.CASCADE,
        blank=False,
        null=False,
    )
    timestamp = models.DateTimeField()

    objects = RestrictedQuerySet.as_manager()

    def __str__(self):
        return str(self.name)
