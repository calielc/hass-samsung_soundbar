"""Shared base for the entities of a Samsung Soundbar."""

from __future__ import annotations

from homeassistant.helpers.device_registry import (
    CONNECTION_NETWORK_MAC,
    DeviceInfo,
    format_mac,
)
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN, MANUFACTURER
from .coordinator import SoundbarConfigEntry, SoundbarCoordinator


def device_id_of(entry: SoundbarConfigEntry) -> str:
    """Return the id that identifies the soundbar device."""
    return entry.unique_id or entry.entry_id


def build_device_info(
    coordinator: SoundbarCoordinator, entry: SoundbarConfigEntry
) -> DeviceInfo:
    """Return the device of the soundbar, shared by all of its entities."""
    info = coordinator.info
    return DeviceInfo(
        identifiers={(DOMAIN, device_id_of(entry))},
        connections={(CONNECTION_NETWORK_MAC, format_mac(info.mac))}
        if info.mac
        else set(),
        manufacturer=MANUFACTURER,
        model=info.model,
        name=entry.title,
        sw_version=info.sw_version,
    )


class SoundbarEntity(CoordinatorEntity[SoundbarCoordinator]):
    """Base class of the entities that follow the coordinator of a soundbar."""

    _attr_has_entity_name = True

    def __init__(
        self, coordinator: SoundbarCoordinator, entry: SoundbarConfigEntry, key: str
    ) -> None:
        """Initialize the entity."""
        super().__init__(coordinator)
        self._attr_unique_id = f"{device_id_of(entry)}_{key}"
        self._attr_device_info = build_device_info(coordinator, entry)
