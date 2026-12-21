"""Volume and source sensors of the Samsung Soundbar integration."""

from __future__ import annotations

from homeassistant.components.sensor import SensorEntity, SensorStateClass
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .coordinator import SoundbarConfigEntry, SoundbarCoordinator
from .entity import SoundbarEntity


async def async_setup_entry(
    hass: HomeAssistant,
    entry: SoundbarConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the volume and source sensors of a soundbar."""
    coordinator = entry.runtime_data
    async_add_entities(
        [
            SoundbarVolumeSensor(coordinator, entry),
            SoundbarSourceSensor(coordinator, entry),
        ]
    )


class SoundbarVolumeSensor(SoundbarEntity, SensorEntity):
    """The volume as the soundbar reports it, before the max volume scaling."""

    _attr_translation_key = "volume"
    _attr_icon = "mdi:volume-high"
    _attr_state_class = SensorStateClass.MEASUREMENT

    def __init__(
        self, coordinator: SoundbarCoordinator, entry: SoundbarConfigEntry
    ) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator, entry, "volume")

    @property
    def native_value(self) -> int | None:
        """Return the volume of the soundbar."""
        return self.coordinator.data.volume


class SoundbarSourceSensor(SoundbarEntity, SensorEntity):
    """The input the soundbar plays now."""

    _attr_translation_key = "source"
    _attr_icon = "mdi:import"

    def __init__(
        self, coordinator: SoundbarCoordinator, entry: SoundbarConfigEntry
    ) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator, entry, "source")

    @property
    def native_value(self) -> str | None:
        """Return the current input."""
        return self.coordinator.data.source
