# -*- coding: utf-8 -*-
"""Kategorier-flikens paneler anpassas till fönstret och går att dra."""
from __future__ import annotations

from pathlib import Path

import pdfsorter as P
import pdfsorter_data as D

ROOT = Path(__file__).resolve().parents[1]


def test_pane_ratio_validation_and_defaults():
    assert P.normalize_category_pane_ratios(None) == [0.47, 0.23, 0.30]
    assert P.normalize_category_pane_ratios([1, 1, 2]) == [0.25, 0.25, 0.5]
    assert P.normalize_category_pane_ratios([0.5, 0.2]) == [0.47, 0.23, 0.30]
    assert P.normalize_category_pane_ratios([0.1, 0.2, 0.7]) == [
        0.47, 0.23, 0.30]
    assert P.normalize_category_pane_ratios([float("nan"), 0.2, 0.8]) == [
        0.47, 0.23, 0.30]
    assert D.DEFAULT_SETTINGS["category_pane_ratios"] == []


class _Panes:
    def __init__(self, width, positions=(400, 650)):
        self.width = width
        self.positions = list(positions)

    def winfo_width(self):
        return self.width

    def sashpos(self, index, *args):
        if args:
            self.positions[index] = args[0]
        return self.positions[index]


def test_dragged_pane_widths_are_saved_as_screen_independent_ratios(monkeypatch):
    saved = []
    monkeypatch.setattr(P, "save_settings", lambda settings: saved.append(
        dict(settings)))
    app = object.__new__(P.App)
    app.category_panes = _Panes(1000, (400, 650))
    app.settings = {}

    P.App._save_category_pane_layout(app)

    assert app.settings["category_pane_ratios"] == [0.4, 0.25, 0.35]
    assert saved[-1]["category_pane_ratios"] == [0.4, 0.25, 0.35]


def test_saved_ratios_restore_to_new_window_width():
    app = object.__new__(P.App)
    app.category_panes = _Panes(2000, (0, 0))
    app.settings = {"category_pane_ratios": [0.4, 0.3, 0.3]}

    P.App._restore_category_pane_layout(app)

    assert app.category_panes.positions == [800, 1400]


def test_sash_layout_and_two_line_toolbar_are_installed():
    source = (ROOT / "pdfsorter.py").read_text(encoding="utf-8")
    tab = source[source.index("    def _build_cats_tab("):
                      source.index("    def _save_category_pane_layout(")]

    assert "ttk.Panedwindow(f, orient=\"horizontal\")" in tab
    assert "self.category_panes.add(support_card, weight=5)" in tab
    assert "self.category_panes.add(linked_card, weight=2)" in tab
    assert "self.category_panes.add(folder_card, weight=3)" in tab
    assert '"<ButtonRelease-1>"' in tab
    assert "select_row = ttk.Frame(catbar" in tab
    assert "cat_actions = ttk.Frame(catbar" in tab
    assert 'self.kw_tree.configure(yscrollcommand=ksb.set, xscrollcommand=kw_xsb.set)' in tab
    assert "xscrollcommand=map_xscroll.set" in tab
    assert "lambda event, label=folder_hint: fit_wrap(label, event)" in tab


def test_main_window_can_fit_a_half_screen_width():
    source = (ROOT / "pdfsorter.py").read_text(encoding="utf-8")
    assert "_fit_geometry(self.root, 1280, 880, 760, 600)" in source


def test_priority_columns_are_visible_first_on_narrow_windows():
    assert P.KW_COLUMNS == (
        "word", "kind", "folder", "std", "weight", "whole", "hits")
