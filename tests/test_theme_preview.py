"""Tests for :mod:`manim_themes.theme_preview`.

``theme_preview`` only builds mobjects (lines + ``m.Text`` labels via pango);
no rendering and no network are involved (AGENTS.md §6.2).
"""

from __future__ import annotations

import manim as m

from manim_themes.theme_preview import theme_preview


def test_theme_preview_returns_populated_vgroup():
    preview = theme_preview()
    assert isinstance(preview, m.VGroup)
    assert len(preview.submobjects) > 0
