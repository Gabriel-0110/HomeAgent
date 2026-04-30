"""Model profile manager."""

from __future__ import annotations

from . import config

_active_profile: str = "default"


def get_active_profile_name() -> str:
    return _active_profile


def get_active_profile() -> dict:
    profiles = config.load_model_profiles()
    return profiles.get(_active_profile, profiles.get("default", {}))


def set_active_profile(name: str) -> dict | None:
    global _active_profile
    profiles = config.load_model_profiles()
    if name not in profiles:
        return None
    _active_profile = name
    return profiles[name]


def list_profiles() -> dict:
    return config.load_model_profiles()
