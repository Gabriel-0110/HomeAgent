"""Tests for Home Assistant summary parsing with mocked entity data."""

import sys
import os
from unittest.mock import patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from gateway.app.clients import home_assistant_client

MOCK_STATES = [
    {"entity_id": "light.living_room", "state": "on", "attributes": {"friendly_name": "Living Room Light"}},
    {"entity_id": "light.bedroom", "state": "off", "attributes": {"friendly_name": "Bedroom Light"}},
    {"entity_id": "light.kitchen", "state": "on", "attributes": {"friendly_name": "Kitchen Light"}},
    {"entity_id": "switch.coffee_maker", "state": "on", "attributes": {"friendly_name": "Coffee Maker"}},
    {"entity_id": "switch.tv_plug", "state": "off", "attributes": {"friendly_name": "TV Plug"}},
    {"entity_id": "binary_sensor.front_door", "state": "on", "attributes": {"friendly_name": "Front Door", "device_class": "door"}},
    {"entity_id": "binary_sensor.back_window", "state": "off", "attributes": {"friendly_name": "Back Window", "device_class": "window"}},
    {"entity_id": "binary_sensor.hallway_motion", "state": "on", "attributes": {"friendly_name": "Hallway Motion", "device_class": "motion"}},
    {"entity_id": "camera.front_porch", "state": "unavailable", "attributes": {"friendly_name": "Front Porch Camera"}},
    {"entity_id": "climate.thermostat", "state": "heat", "attributes": {"friendly_name": "Thermostat", "current_temperature": 72, "hvac_action": "heating"}},
    {"entity_id": "sensor.temperature", "state": "unavailable", "attributes": {"friendly_name": "Outdoor Temp"}},
]


def _mock_summarize():
    """Call summarize_home with mocked states."""
    with patch.object(home_assistant_client, "get_states", return_value=MOCK_STATES):
        with patch.object(home_assistant_client.config, "HOME_ASSISTANT_TOKEN", "fake-token"):
            return home_assistant_client.summarize_home()


def test_summary_has_no_error():
    summary = _mock_summarize()
    assert summary["error"] is None


def test_lights_on():
    summary = _mock_summarize()
    assert "Living Room Light" in summary["lights_on"]
    assert "Kitchen Light" in summary["lights_on"]
    assert "Bedroom Light" not in summary["lights_on"]
    assert len(summary["lights_on"]) == 2


def test_switches_on():
    summary = _mock_summarize()
    assert "Coffee Maker" in summary["switches_on"]
    assert len(summary["switches_on"]) == 1


def test_open_doors_windows():
    summary = _mock_summarize()
    assert "Front Door" in summary["open_doors_windows"]
    assert "Back Window" not in summary["open_doors_windows"]


def test_motion_active():
    summary = _mock_summarize()
    assert "Hallway Motion" in summary["motion_active"]


def test_cameras_unavailable():
    summary = _mock_summarize()
    assert "Front Porch Camera" in summary["cameras_unavailable"]


def test_climate():
    summary = _mock_summarize()
    assert len(summary["climate"]) == 1
    entry = summary["climate"][0]
    assert entry["name"] == "Thermostat"
    assert entry["current_temperature"] == 72
    assert entry["hvac_action"] == "heating"


def test_unavailable_non_camera():
    summary = _mock_summarize()
    assert "Outdoor Temp" in summary["unavailable"]
    assert "Front Porch Camera" not in summary["unavailable"]


def test_format_voice_summary():
    summary = _mock_summarize()
    voice = home_assistant_client.format_voice_summary(summary)
    assert isinstance(voice, str)
    assert len(voice) > 0
    assert "2 lights on" in voice.lower()
    assert "front door" in voice.lower()
    assert "thermostat" in voice.lower()


def test_format_voice_not_configured():
    voice = home_assistant_client.format_voice_summary({"error": "not_configured"})
    assert "not connected" in voice.lower()


def test_format_voice_unreachable():
    voice = home_assistant_client.format_voice_summary({"error": "unreachable"})
    assert "could not reach" in voice.lower()
