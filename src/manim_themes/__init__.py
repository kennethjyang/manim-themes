"""
manim_themes
============

A Manim plugin that applies [iTerm2 color schemes](https://iterm2colorschemes.com)
to Manim Community Edition scenes.

Public API:

- :func:`apply_theme` — apply a named theme to a Manim scene
- :func:`download_iterm2_theme` — download a theme file from the upstream repository
- :func:`load_iterm2_theme` — load a theme as a dictionary (downloading it if needed)
"""

from manim_themes.manim_theme import (
    apply_theme,
    download_iterm2_theme,
    load_iterm2_theme,
)

__all__ = [
    "apply_theme",
    "download_iterm2_theme",
    "load_iterm2_theme",
]
