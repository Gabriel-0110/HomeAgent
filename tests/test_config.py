"""Tests for gateway config and model profile loading."""

import sys
import os
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from gateway.app import config


def test_model_profiles_file_exists():
    assert config.MODEL_PROFILES_PATH.exists(), f"Missing: {config.MODEL_PROFILES_PATH}"


def test_model_profiles_valid_json():
    with open(config.MODEL_PROFILES_PATH) as f:
        data = json.load(f)
    assert isinstance(data, dict)


def test_load_model_profiles():
    profiles = config.load_model_profiles()
    assert isinstance(profiles, dict)
    assert "default" in profiles


def test_default_profile_has_required_keys():
    profiles = config.load_model_profiles()
    default = profiles["default"]
    assert "model" in default
    assert "system_prompt" in default
    assert "temperature" in default


def test_default_config_values():
    assert config.ENABLE_HOME_CONTROL is False or isinstance(config.ENABLE_HOME_CONTROL, bool)
    assert config.HOME_CONTROL_DRY_RUN is True or isinstance(config.HOME_CONTROL_DRY_RUN, bool)
    assert config.MAX_VOICE_REPLY_CHARS > 0
    assert config.REQUEST_TIMEOUT_SECONDS > 0
