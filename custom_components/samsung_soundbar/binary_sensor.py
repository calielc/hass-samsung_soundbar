"""Mute sensor of the Samsung Soundbar integration."""

from __future__ import annotations

from homeassistant.components.binary_sensor import BinarySensorEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .coordinator import SoundbarConfigEntry, SoundbarCoordinator
from .entity import SoundbarEntity


async def async_setup_entry(
    hass: HomeAssistant,
    entry: SoundbarConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the mute sensor of a soundbar."""
    async_add_entities([SoundbarMutedSensor(entry.runtime_data, entry)])


class SoundbarMutedSensor(SoundbarEntity, BinarySensorEntity):
    """On when the soundbar is muted."""

    _attr_translation_key = "muted"
    _attr_icon = "mdi:volume-off"

    def __init__(
        self, coordinator: SoundbarCoordinator, entry: SoundbarConfigEntry
    ) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator, entry, "muted")

    @property
    def is_on(self) -> bool | None:
        """Return True if the soundbar is muted."""
        return self.coordinator.data.muted
