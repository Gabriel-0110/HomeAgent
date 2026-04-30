"""Tests for the profile manager."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from gateway.app import profiles


def test_default_profile_is_default():
    assert profiles.get_active_profile_name() == "default"


def test_list_profiles_returns_dict():
    result = profiles.list_profiles()
    assert isinstance(result, dict)
    assert "default" in result


def test_get_active_profile_returns_dict():
    profile = profiles.get_active_profile()
    assert isinstance(profile, dict)
    assert "model" in profile


def test_set_valid_profile():
    available = profiles.list_profiles()
    if "fast" in available:
        result = profiles.set_active_profile("fast")
        assert result is not None
        assert profiles.get_active_profile_name() == "fast"
        profiles.set_active_profile("default")


def test_set_invalid_profile():
    result = profiles.set_active_profile("nonexistent_profile_xyz")
    assert result is None


def test_profile_has_required_keys():
    profile = profiles.get_active_profile()
    assert "model" in profile
    assert "system_prompt" in profile
