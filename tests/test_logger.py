"""Tests for :mod:`manim_themes.logger`."""

from __future__ import annotations

import logging

from manim_themes.logger import log


def test_log_is_shared_logger():
    assert isinstance(log, logging.Logger)
    assert log.name == "rich"


def test_log_emits_records(caplog):
    with caplog.at_level(logging.INFO, logger="rich"):
        log.info("hello from test")
    assert "hello from test" in caplog.text
