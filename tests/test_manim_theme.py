"""Tests for :mod:`manim_themes.manim_theme`.

Covers pure color derivation, theme download/caching (mocked ``requests``,
no real network), theme-name validation, and the full ``apply_theme`` flow
against a stub scene with the real ``manim`` 0.22.x API (no rendering —
AGENTS.md §3.5/§6.1/§6.2, design D5).
"""

from __future__ import annotations

import functools
import io
import plistlib
import re
from typing import cast
from unittest import mock

import manim as m
import pytest

from manim_themes.manim_theme import (
    apply_theme,
    convert_colors_to_manim_colors,
    download_iterm2_theme,
    load_iterm2_theme,
    rgb_dict_to_hex,
)

#: Classes whose ``__init__`` ``apply_theme`` adjusts via ``set_default``.
#: Snapshotted/restored by ``restore_manim_state`` so default adjustments
#: never leak between tests (design D5 pollution guard).
_ADJUSTED_CLASSES = (
    m.Text,
    m.Tex,
    m.MathTex,
    m.Mobject,
    m.VMobject,
    m.Rectangle,
    m.AnnotationDot,
    m.Arc,
    m.AnnularSector,
    m.Angle,
    m.Annulus,
    m.Arrow,
    m.Arrow3D,
    m.ArrowVectorField,
    m.Code,
    m.CubicBezier,
    m.DashedVMobject,
    m.Dot,
    m.Dot3D,
    m.Line,
    m.Line3D,
    m.MarkupText,
    m.Polygon,
    m.SingleStringMathTex,
    m.StreamLines,
    m.TracedPath,
    m.VectorField,
    m.NumberPlane,
    m.Table,
)

_MISSING = object()


def _color(r: float, g: float, b: float) -> dict[str, object]:
    """Build one iTerm2 color entry with the components ``rgb_dict_to_hex`` reads."""
    return {
        "Red Component": r,
        "Green Component": g,
        "Blue Component": b,
        "Alpha Component": 1.0,
        "Color Space": "sRGB",
    }


def _fixture_theme() -> dict[str, dict[str, object]]:
    """A theme dict with a distinct color for every key ``apply_theme`` reads."""
    theme = {
        f"Ansi {i} Color": _color(i / 15.0, (15 - i) / 15.0, 0.5) for i in range(10)
    }
    theme.update({f"Ansi {i} Color": _color(0.2, 0.4, 0.6) for i in (11, 13)})
    theme["Background Color"] = _color(0.1, 0.1, 0.2)
    return theme


class _StubCamera:
    """Minimal camera stand-in: ``apply_theme`` only assigns ``background_color``."""

    background_color: object = None


class _StubScene:
    """Minimal scene stand-in for ``apply_theme`` (no rendering, AGENTS.md §6.2)."""

    def __init__(self) -> None:
        self.camera = _StubCamera()


def _make_scene() -> m.Scene:
    """Return the stub scene cast to ``m.Scene``.

    ``apply_theme`` is annotated with ``manim.Scene``, but the test double only
    needs a ``.camera`` accepting ``background_color`` (design D5); the cast is
    a type-checking-only construct with no runtime effect.
    """
    return cast(m.Scene, _StubScene())


@pytest.fixture(autouse=True)
def _no_network():
    """Fail any test that reaches the network through the download path."""
    with mock.patch(
        "manim_themes.manim_theme.requests.get",
        side_effect=AssertionError("network access in tests"),
    ):
        yield


@pytest.fixture
def restore_manim_state():
    """Save/restore every ``manim`` module attribute ``apply_theme`` mutates.

    ``apply_theme`` overrides module-level color constants and wraps class
    ``__init__`` via ``set_default``; without this guard those mutations leak
    process-wide into other tests (design D5).
    """
    manim_color_type = type(m.WHITE)
    saved_colors = {
        name: value
        for name in dir(m)
        if isinstance(value := getattr(m, name), manim_color_type)
    }
    saved_inits = {
        cls: cls.__dict__.get("__init__", _MISSING) for cls in _ADJUSTED_CLASSES
    }
    yield
    for name, value in saved_colors.items():
        setattr(m, name, value)
    for cls, init in saved_inits.items():
        if init is _MISSING:
            if "__init__" in cls.__dict__:
                delattr(cls, "__init__")
        else:
            cls.__init__ = init


@pytest.fixture
def cached_theme(tmp_path):
    """Write the fixture theme into a themes dir; return ``(themes_dir, name)``."""
    themes_dir = tmp_path / "themes"
    themes_dir.mkdir()
    with open(themes_dir / "TestTheme.itermcolors", "wb") as f:
        plistlib.dump(_fixture_theme(), f)
    return str(themes_dir), "TestTheme"


class TestRgbDictToHex:
    def test_exact_values(self):
        assert rgb_dict_to_hex(_color(1.0, 0.5, 0.25)) == "#FF8040"

    def test_black_and_white(self):
        assert rgb_dict_to_hex(_color(0.0, 0.0, 0.0)) == "#000000"
        assert rgb_dict_to_hex(_color(1.0, 1.0, 1.0)) == "#FFFFFF"

    def test_rounding_to_nearest_byte(self):
        # 0.501 * 255 = 127.755 -> 128 = 0x80
        assert rgb_dict_to_hex(_color(0.501, 0.0, 1.0)) == "#8000FF"


class TestConvertColorsToManimColors:
    def test_converts_every_entry(self):
        theme = _fixture_theme()
        result = convert_colors_to_manim_colors(theme)
        assert set(result) == set(theme)
        assert all(isinstance(c, type(m.WHITE)) for c in result.values())
        assert str(result["Ansi 7 Color"]) == rgb_dict_to_hex(theme["Ansi 7 Color"])
        assert str(result["Background Color"]) == rgb_dict_to_hex(
            theme["Background Color"]
        )


class TestDownloadIterm2Theme:
    def test_download_writes_file_and_percent_encodes_url(self, tmp_path):
        response = mock.Mock(status_code=200, content=b"plist-bytes")
        with mock.patch(
            "manim_themes.manim_theme.requests.get", return_value=response
        ) as get:
            download_iterm2_theme("Default Dark", str(tmp_path))
        url = get.call_args[0][0]
        assert url.startswith("https://raw.githubusercontent.com/")
        assert url.endswith("/Default%20Dark.itermcolors")
        assert (tmp_path / "Default Dark.itermcolors").read_bytes() == b"plist-bytes"

    def test_unknown_theme_raises_file_not_found_naming_theme(self, tmp_path):
        response = mock.Mock(status_code=404)
        with mock.patch("manim_themes.manim_theme.requests.get", return_value=response):
            with pytest.raises(FileNotFoundError, match="NoSuchTheme"):
                download_iterm2_theme("NoSuchTheme", str(tmp_path))


class TestThemeNameValidation:
    @pytest.mark.parametrize(
        "bad_name",
        [
            "a/b",  # path separator
            "..",  # parent-directory reference
            "../etc/passwd",  # traversal
            "a\\b",  # Windows separator
            "theme:name",  # URL scheme character
            "Bad\x00Name",  # URL control character
            "a..b",  # parent-directory reference embedded
            "",  # empty
            "café",  # outside the ASCII allowlist
        ],
    )
    def test_download_rejects_invalid_names_before_network(self, bad_name, tmp_path):
        with mock.patch("manim_themes.manim_theme.requests.get") as get:
            with pytest.raises(
                ValueError, match=None if not bad_name else re.escape(bad_name)
            ):
                download_iterm2_theme(bad_name, str(tmp_path))
        get.assert_not_called()

    @pytest.mark.parametrize("bad_name", ["../../evil", "a/b"])
    def test_load_rejects_invalid_names(self, bad_name, tmp_path):
        with mock.patch("manim_themes.manim_theme.requests.get") as get:
            with pytest.raises(ValueError):
                load_iterm2_theme(bad_name, str(tmp_path))
        get.assert_not_called()

    @pytest.mark.parametrize(
        "good_name",
        ["Blazer", "Default Dark", "theme_v2-1.0", "Hybrid 0.5", "Dracula+"],
    )
    def test_valid_names_pass(self, good_name):
        # No exception: names within the allowlist (including spaces) are accepted.
        from manim_themes.manim_theme import _validate_theme_name

        _validate_theme_name(good_name)


class TestLoadIterm2Theme:
    def test_cached_file_skips_network(self, cached_theme):
        themes_dir, name = cached_theme
        theme = load_iterm2_theme(name, themes_dir)
        assert theme["Background Color"]["Red Component"] == pytest.approx(0.1)

    def test_missing_file_downloads_then_loads(self, tmp_path):
        theme = _fixture_theme()
        buf = io.BytesIO()
        plistlib.dump(theme, buf)
        response = mock.Mock(status_code=200, content=buf.getvalue())
        with mock.patch(
            "manim_themes.manim_theme.requests.get", return_value=response
        ) as get:
            loaded = load_iterm2_theme("FreshTheme", str(tmp_path))
        get.assert_called_once()
        assert loaded["Background Color"]["Red Component"] == pytest.approx(0.1)


class TestApplyTheme:
    def test_background_and_palette_overrides_land(
        self, cached_theme, restore_manim_state
    ):
        themes_dir, name = cached_theme
        stub = _StubScene()
        apply_theme(
            manim_scene=cast(m.Scene, stub), theme_name=name, themes_dir=themes_dir
        )
        theme = _fixture_theme()
        assert str(stub.camera.background_color) == rgb_dict_to_hex(
            theme["Background Color"]
        )
        assert str(m.WHITE) == rgb_dict_to_hex(theme["Ansi 7 Color"])
        assert str(m.BLACK) == rgb_dict_to_hex(theme["Ansi 0 Color"])
        assert str(m.BLUE) == rgb_dict_to_hex(theme["Ansi 4 Color"])
        assert str(m.GRAY) == rgb_dict_to_hex(theme["Ansi 8 Color"])

    def test_default_constructor_adjustments_land(
        self, cached_theme, restore_manim_state
    ):
        themes_dir, name = cached_theme
        apply_theme(manim_scene=_make_scene(), theme_name=name, themes_dir=themes_dir)
        theme = _fixture_theme()
        expected_white = rgb_dict_to_hex(theme["Ansi 7 Color"])
        expected_gray = rgb_dict_to_hex(theme["Ansi 8 Color"])

        # set_default stores a partialmethod wrapping __init__ on the class.
        text_init = m.Text.__dict__["__init__"]
        assert isinstance(text_init, functools.partialmethod)
        assert str(text_init.keywords["color"]) == expected_white

        # NumberPlane class defaults carry the background/axis configs (task 2.2).
        np_init = m.NumberPlane.__dict__["__init__"]
        assert isinstance(np_init, functools.partialmethod)
        assert (
            str(np_init.keywords["background_line_style"]["stroke_color"])
            == expected_gray
        )
        assert str(np_init.keywords["x_axis_config"]["stroke_color"]) == expected_white
        assert str(np_init.keywords["y_axis_config"]["stroke_color"]) == expected_white

        # Consumer-visible check: a fresh Rectangle picks up the themed default.
        assert str(m.Rectangle().color) == expected_white

    def test_numberplane_is_never_instantiated_by_apply_theme(
        self, cached_theme, restore_manim_state, monkeypatch
    ):
        themes_dir, name = cached_theme

        def _boom(self, *args, **kwargs):
            raise AssertionError("NumberPlane must not be instantiated by apply_theme")

        monkeypatch.setattr(m.NumberPlane, "__init__", _boom)
        apply_theme(manim_scene=_make_scene(), theme_name=name, themes_dir=themes_dir)
        # Defaults still landed on the class (set_default wraps, never instantiates).
        np_init = m.NumberPlane.__dict__["__init__"]
        assert isinstance(np_init, functools.partialmethod)
        assert "background_line_style" in np_init.keywords

    def test_skip_default_constructor_adjustment(
        self, cached_theme, restore_manim_state
    ):
        themes_dir, name = cached_theme
        stub = _StubScene()
        apply_theme(
            manim_scene=cast(m.Scene, stub),
            theme_name=name,
            themes_dir=themes_dir,
            skip_default_constructor_adjustment=True,
        )
        theme = _fixture_theme()
        # Background and palette overrides still apply...
        assert str(stub.camera.background_color) == rgb_dict_to_hex(
            theme["Background Color"]
        )
        assert str(m.WHITE) == rgb_dict_to_hex(theme["Ansi 7 Color"])
        # ...but no mobject default colors are changed.
        for cls in _ADJUSTED_CLASSES:
            init = cls.__dict__.get("__init__")
            assert not isinstance(init, functools.partialmethod), cls

    def test_theme_name_with_spaces_loads_from_cache(
        self, tmp_path, restore_manim_state
    ):
        themes_dir = tmp_path / "themes"
        themes_dir.mkdir()
        with open(themes_dir / "My Favorite Theme.itermcolors", "wb") as f:
            plistlib.dump(_fixture_theme(), f)
        stub = _StubScene()
        apply_theme(
            manim_scene=cast(m.Scene, stub),
            theme_name="My Favorite Theme",
            themes_dir=str(themes_dir),
        )
        assert str(stub.camera.background_color) == rgb_dict_to_hex(
            _fixture_theme()["Background Color"]
        )
