"""Tests for the volume, source and muted entities."""

from __future__ import annotations

from homeassistant.config_entries import SOURCE_USER
from homeassistant.const import STATE_OFF, STATE_ON, STATE_UNAVAILABLE
from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr, entity_registry as er

from custom_components.samsung_soundbar.const import DOMAIN

VOLUME = "sensor.living_room_volume"
SOURCE = "sensor.living_room_source"
MUTED = "binary_sensor.living_room_muted"


async def _setup(hass: HomeAssistant) -> None:
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}
    )
    await hass.config_entries.flow.async_configure(
        result["flow_id"], {"host": "10.0.0.5"}
    )
    await hass.async_block_till_done()


async def test_entities_share_one_device(hass: HomeAssistant, soundbar) -> None:
    """The media player and the three sensors belong to one device."""
    await _setup(hass)
    entity_registry = er.async_get(hass)
    entries = er.async_entries_for_config_entry(
        entity_registry, hass.config_entries.async_entries(DOMAIN)[0].entry_id
    )
    assert {entry.domain for entry in entries} == {
        "media_player",
        "sensor",
        "binary_sensor",
    }
    assert len(entries) == 4
    assert len({entry.device_id for entry in entries}) == 1
    assert len({entry.unique_id for entry in entries}) == 4
    device = dr.async_get(hass).async_get(entries[0].device_id)
    assert device.name == "Living room"
    assert device.model == "HW-Q90R"


async def test_values_follow_the_soundbar(hass: HomeAssistant, soundbar) -> None:
    """The sensors show the raw volume, the source and the mute state."""
    await _setup(hass)
    assert hass.states.get(VOLUME).state == "10"
    assert hass.states.get(SOURCE).state == "hdmi1"
    assert hass.states.get(MUTED).state == STATE_OFF

    soundbar.volume = 25
    soundbar.function = "optical"
    soundbar.mute = "on"
    coordinator = hass.config_entries.async_entries(DOMAIN)[0].runtime_data
    await coordinator.async_refresh()
    await hass.async_block_till_done()

    assert hass.states.get(VOLUME).state == "25"
    assert hass.states.get(SOURCE).state == "optical"
    assert hass.states.get(MUTED).state == STATE_ON


async def test_unavailable_when_unreachable(hass: HomeAssistant, soundbar) -> None:
    """The sensors are unavailable, not 0 or off, when the soundbar is gone."""
    await _setup(hass)
    soundbar.online = False
    coordinator = hass.config_entries.async_entries(DOMAIN)[0].runtime_data
    await coordinator.async_refresh()
    await hass.async_block_till_done()

    for entity_id in (VOLUME, SOURCE, MUTED):
        assert hass.states.get(entity_id).state == STATE_UNAVAILABLE
