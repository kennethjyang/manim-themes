"""Tests for :mod:`manim_themes.docbuild.manta_directive`.

The directive's ``run`` renders Manim videos and is deliberately not
exercised here (AGENTS.md §6.2); these tests cover import, directive
metadata, the pure name-list helper, and Sphinx ``setup`` wiring.
"""

from __future__ import annotations

from unittest import mock

from manim_themes.docbuild.manta_directive import (
    ManimDirective,
    process_name_list,
    setup,
)


def test_directive_metadata():
    assert ManimDirective.has_content is True
    assert ManimDirective.required_arguments == 1
    assert ManimDirective.optional_arguments == 0
    assert ManimDirective.final_argument_whitespace is True
    # docutils types Directive.option_spec as Optional; this directive sets a dict.
    option_spec = ManimDirective.option_spec
    assert option_spec is not None
    assert "quality" in option_spec
    assert "ref_classes" in option_spec
    assert "ref_functions" in option_spec
    assert "ref_methods" in option_spec


def test_process_name_list():
    assert process_name_list("Tex TexTemplate", "class") == [
        ":class:`~.Tex`",
        ":class:`~.TexTemplate`",
    ]
    assert process_name_list("Scene.play Mobject.rotate", "func") == [
        ":func:`~.Scene.play`",
        ":func:`~.Mobject.rotate`",
    ]
    assert process_name_list("", "class") == []


def test_setup_registers_directive_and_node():
    app = mock.Mock()
    metadata = setup(app)
    app.add_directive.assert_called_once_with("manim", ManimDirective)
    app.add_node.assert_called_once()
    assert metadata == {"parallel_read_safe": False, "parallel_write_safe": True}
