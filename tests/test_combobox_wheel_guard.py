# -*- coding: utf-8 -*-
"""Alla rullgardinsmenyer (TCombobox) ignorerar musscroll om de inte aktivt öppnats."""
from __future__ import annotations

import ast
from pathlib import Path
from types import SimpleNamespace

import pytest

import pdfsorter as P
import pdfsorter_theme as T

ROOT = Path(__file__).resolve().parents[1]


class _FakeTk:
    def __init__(self, mapped: bool = False, grab: str = ""):
        self.mapped = mapped
        self.grab = grab
        self.calls: list[tuple] = []

    def call(self, *args):
        self.calls.append(args)
        if args[:1] == ("ttk::combobox::PopdownWindow",):
            return f"{args[1]}.popdown"
        if args[:2] == ("winfo", "ismapped"):
            target = str(args[2])
            if target.endswith(".popdown"):
                return 1 if self.mapped else 0
            return 0
        if args == ("grab", "current"):
            return self.grab
        return ""


class _FakeWidget:
    def __init__(self, klass: str, *, master=None, tk=None, name=".!cb"):
        self._klass = klass
        self.master = master
        self.tk = tk
        self._name = name

    def winfo_class(self):
        return self._klass

    def __str__(self):
        return self._name


class _FakeCanvas:
    def __init__(self):
        self.scrolls: list[tuple[int, str]] = []

    def yview_scroll(self, steps: int, units: str):
        self.scrolls.append((steps, units))


def test_install_combobox_wheel_guard_replaces_default_class_bindings():
    calls = []

    class _FakeRoot:
        def bind_class(self, cls, seq=None, func=None, add=None):
            if seq is None:
                return ("<MouseWheel>", "<Option-MouseWheel>", "<Button-4>",
                        "<KeyRelease>")
            calls.append((cls, seq, func, add))

    root = _FakeRoot()
    P.install_combobox_wheel_guard(root)

    bound_seqs = [seq for cls, seq, _fn, add in calls if cls == "TCombobox"]
    assert "<MouseWheel>" in bound_seqs
    assert "<Shift-MouseWheel>" in bound_seqs
    assert "<Option-MouseWheel>" in bound_seqs
    assert "<Button-4>" in bound_seqs
    assert "<Button-5>" in bound_seqs
    assert "<KeyRelease>" not in bound_seqs
    # Must replace Tk's built-in class scroll scripts (add must be None).
    assert all(add is None for _c, _s, _f, add in calls)
    assert getattr(root, "_combobox_wheel_guard_installed", False) is True


def test_closed_combobox_wheel_never_activates_and_scrolls_enclosing_tab(
        monkeypatch):
    fake_tk = _FakeTk(mapped=False, grab="")
    canvas = _FakeCanvas()
    frame = _FakeWidget("TFrame", master=canvas, name=".!canvas.!frame")
    combo = _FakeWidget("TCombobox", master=frame, tk=fake_tk,
                        name=".!canvas.!frame.!cb")
    app = SimpleNamespace(
        _scroll_canvases=[(canvas, "inställningar")],
        _widget_in_canvas=P.App._widget_in_canvas,
    )
    monkeypatch.setattr(P, "_TAB_WHEEL_APP", app)

    event = SimpleNamespace(widget=combo, delta=-120, num=0)
    assert P._combobox_wheel(event) == "break"
    assert canvas.scrolls == [(3, "units")]
    # Must never attempt to scroll a closed popdown listbox.
    assert not any("yview" in c for c in fake_tk.calls)


def test_closed_combobox_in_non_scrollable_dialog_still_blocks_wheel(
        monkeypatch):
    fake_tk = _FakeTk(mapped=False, grab="")
    dialog = _FakeWidget("Toplevel", tk=fake_tk, name=".!toplevel")
    combo = _FakeWidget("TCombobox", master=dialog, tk=fake_tk,
                        name=".!toplevel.!cb")
    monkeypatch.setattr(P, "_TAB_WHEEL_APP", None)

    event = SimpleNamespace(widget=combo, delta=120, num=4)
    assert P._combobox_wheel(event) == "break"
    assert not any("yview" in c for c in fake_tk.calls)


def test_open_combobox_popdown_scrolls_listbox_and_blocks_background_tab(
        monkeypatch):
    fake_tk = _FakeTk(mapped=True, grab=".!canvas.!frame.!cb.popdown")
    canvas = _FakeCanvas()
    frame = _FakeWidget("TFrame", master=canvas, name=".!canvas.!frame")
    combo = _FakeWidget("TCombobox", master=frame, tk=fake_tk,
                        name=".!canvas.!frame.!cb")
    other_label = _FakeWidget("TLabel", master=frame, name=".!canvas.!frame.!lbl")
    app = object.__new__(P.App)
    app._scroll_canvases = [(canvas, "inställningar")]
    app.root = SimpleNamespace(
        tk=fake_tk,
        winfo_containing=lambda _x, _y: other_label,
    )
    monkeypatch.setattr(P, "_TAB_WHEEL_APP", app)

    # Wheel over the open combobox scrolls ONLY its popdown listbox, never the tab.
    assert P._combobox_wheel(SimpleNamespace(widget=combo, delta=-120, num=0)) == "break"
    assert (".!canvas.!frame.!cb.popdown.f.l", "yview", "scroll", 1, "units") in fake_tk.calls
    assert canvas.scrolls == []

    # Wheel elsewhere on the tab while a dropdown is open must not slide the tab away.
    assert app._tab_wheel_scroll(
        SimpleNamespace(x_root=5, y_root=5, delta=-120, num=0, widget=other_label)
    ) == "break"
    assert canvas.scrolls == []


def test_tab_wheel_scroll_allows_scrolling_over_closed_real_combobox(
        monkeypatch):
    fake_tk = _FakeTk(mapped=False, grab="")
    canvas = _FakeCanvas()
    frame = _FakeWidget("TFrame", master=canvas, name=".!canvas.!frame")
    combo = _FakeWidget("TCombobox", master=frame, tk=fake_tk,
                        name=".!canvas.!frame.!cb")
    app = object.__new__(P.App)
    app._scroll_canvases = [(canvas, "inställningar")]
    app.root = SimpleNamespace(
        tk=fake_tk,
        winfo_containing=lambda _x, _y: combo,
    )
    assert app._tab_wheel_scroll(
        SimpleNamespace(x_root=12, y_root=12, delta=-120, num=0, widget=None)
    ) == "break"
    assert canvas.scrolls == [(3, "units")]


def test_string_widget_path_in_wheel_event_is_handled_safely(monkeypatch):
    fake_tk = _FakeTk(mapped=False, grab="")
    canvas = _FakeCanvas()
    frame = _FakeWidget("TFrame", master=canvas, name=".!frame")
    combo = _FakeWidget("TCombobox", master=frame, tk=fake_tk, name=".!frame.!cb")
    root = SimpleNamespace(
        tk=fake_tk,
        nametowidget=lambda path: combo if path == ".!frame.!cb" else None,
    )
    app = SimpleNamespace(
        _scroll_canvases=[(canvas, "inställningar")],
        _widget_in_canvas=P.App._widget_in_canvas,
    )
    monkeypatch.setattr(P, "_TAB_WHEEL_APP", app)

    assert P._combobox_wheel(
        SimpleNamespace(widget=".!frame.!cb", delta=0, num=5), root=root
    ) == "break"
    assert canvas.scrolls == [(3, "units")]


def test_guard_is_wired_across_main_window_theme_rebuilds_and_dialogs():
    source = (ROOT / "pdfsorter.py").read_text(encoding="utf-8")
    tree = ast.parse(source)

    def _fn(name: str) -> str:
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name == name:
                return ast.unparse(node)
        raise AssertionError(f"{name} missing")

    assert "install_combobox_wheel_guard(root)" in _fn("install_snabbtangenter")
    assert "install_combobox_wheel_guard(self.root)" in _fn("_apply_dpi_change")
    assert "install_combobox_wheel_guard(self.root)" in _fn("_set_theme")

    review_src = (ROOT / "pdfsorter.py").read_text(encoding="utf-8")
    assert "install_combobox_wheel_guard(self.win)" in review_src
    assert "self.subfolder_combo.bind(_seq, self._combo_wheel)" in review_src
    assert "dropdown_open=self._any_dropdown_open()" in review_src

    theme_src = (ROOT / "pdfsorter_theme.py").read_text(encoding="utf-8")
    assert "def _install_combobox_wheel_guard" in theme_src
    assert "root.bind_class(\"TCombobox\", seq, _guard)" in theme_src


def test_real_tk_combobox_across_tk_and_toplevel_ignores_wheel_when_closed():
    try:
        import tkinter as tk
        from tkinter import ttk
        root = tk.Tk()
    except Exception as exc:
        pytest.skip(f"Tk display unavailable: {exc}")

    try:
        root.withdraw()
        T.Theme(root, ttk)
        P.install_snabbtangenter(root)

        top = tk.Toplevel(root)
        top.withdraw()

        selected_events = []
        cb_root_ro = ttk.Combobox(root, state="readonly",
                                  values=["Ett", "Två", "Tre"])
        cb_root_ro.set("Två")
        cb_root_ro.pack()

        cb_top_ro = ttk.Combobox(top, state="readonly",
                                 values=["Alpha", "Beta", "Gamma"])
        cb_top_ro.set("Beta")
        cb_top_ro.pack()

        cb_top_norm = ttk.Combobox(top, state="normal",
                                   values=["Foo", "Bar", "Baz"])
        cb_top_norm.set("Bar")
        cb_top_norm.pack()

        for cb in (cb_root_ro, cb_top_ro, cb_top_norm):
            cb.bind("<<ComboboxSelected>>",
                    lambda _e, w=cb: selected_events.append(w.get()))

        root.update_idletasks()
        top.update_idletasks()

        for cb in (cb_root_ro, cb_top_ro, cb_top_norm):
            # Both unfocused and focused closed dropdowns must ignore wheel scroll.
            for use_focus in (False, True):
                if use_focus:
                    cb.focus_set()
                    root.update_idletasks()
                for delta in (-120, 120):
                    cb.event_generate("<MouseWheel>", delta=delta)
                root.update_idletasks()

        assert cb_root_ro.get() == "Två"
        assert cb_top_ro.get() == "Beta"
        assert cb_top_norm.get() == "Bar"
        assert selected_events == []
    finally:
        root.destroy()
