# -*- coding: utf-8 -*-
"""Stäng och minimera till systemfältet, med dialogskydd."""
from __future__ import annotations

import ast
from pathlib import Path

import pdfsorter as P
import pdfsorter_data as D

ROOT = Path(__file__).resolve().parents[1]


def test_default_start_is_minimized_and_os_autostart_remains_on():
    assert D.DEFAULT_SETTINGS["autostart"] is True
    assert D.DEFAULT_SETTINGS["start_minimized"] is True
    assert D.DEFAULT_SETTINGS["tray_enabled"] is True
    assert D.DEFAULT_SETTINGS["close_to_tray"] is True
    assert D.DEFAULT_SETTINGS["minimize_to_tray"] is True


def test_minimize_goes_to_tray_by_default_and_for_legacy_missing_key():
    assert P._minimize_action("iconic", {}, True) == "tray"
    assert P._minimize_action("iconic", {"close_to_tray": True},
                              True) == "tray"


def test_minimize_stays_in_taskbar_if_user_turns_it_off():
    assert P._minimize_action("iconic", {"minimize_to_tray": False},
                              True) == "taskbar"


def test_minimize_to_tray_requires_a_tray_icon():
    assert P._minimize_action("iconic", {"minimize_to_tray": True},
                              False) == "taskbar"


def test_modal_review_dialog_keeps_window_in_taskbar():
    assert P._minimize_action("iconic", {"minimize_to_tray": True},
                              True, modal_open=True) == "taskbar"


def test_active_sort_restores_window_instead_of_minimizing():
    assert P._minimize_action("iconic", {"minimize_to_tray": True},
                              True, busy=True) == "restore"


def test_only_a_real_minimize_is_handled():
    for state in ("normal", "withdrawn", "zoomed", ""):
        assert P._minimize_action(state, {"minimize_to_tray": True},
                                  True) == "none"


def test_close_and_minimize_settings_remain_independent():
    assert P._minimize_action(
        "iconic", {"close_to_tray": True, "minimize_to_tray": False},
        True) == "taskbar"
    assert P._minimize_action(
        "iconic", {"close_to_tray": False, "minimize_to_tray": True},
        True) == "tray"


def test_existing_settings_are_migrated_to_tray_for_both_actions_once():
    settings = {
        "tray_enabled": False,
        "close_to_tray": False,
        "minimize_to_tray": False,
    }
    assert D._migrate_tray_behavior(settings)
    assert settings["tray_enabled"] is True
    assert settings["close_to_tray"] is True
    assert settings["minimize_to_tray"] is True
    assert settings["tray_minimize_migrated_v1"] is True


def test_user_can_change_tray_choices_after_one_time_migration():
    settings = {
        "tray_enabled": True,
        "close_to_tray": False,
        "minimize_to_tray": False,
        "tray_minimize_migrated_v1": True,
    }
    assert not D._migrate_tray_behavior(settings)
    assert settings["close_to_tray"] is False
    assert settings["minimize_to_tray"] is False


def test_autostart_minimized_migration_is_one_time():
    settings = {"autostart": False, "start_minimized": False,
                "tray_enabled": False}
    assert D._migrate_autostart_minimized(settings)
    assert settings["autostart"] is True
    assert settings["start_minimized"] is True
    assert settings["tray_enabled"] is True
    assert settings["autostart_minimized_migrated_v1"] is True
    settings["autostart"] = False
    settings["start_minimized"] = False
    assert not D._migrate_autostart_minimized(settings)
    assert settings["autostart"] is False
    assert settings["start_minimized"] is False


def test_manual_start_visible_migration_is_one_time():
    settings = {"start_minimized": True}
    assert D._migrate_manual_start_visible(settings)
    assert settings["start_minimized"] is False
    assert settings["manual_start_visible_migrated_v1"] is True
    settings["start_minimized"] = True
    assert not D._migrate_manual_start_visible(settings)
    assert settings["start_minimized"] is True


def test_latest_startup_migration_enables_minimized_start_once():
    settings = {"autostart": True, "start_minimized": False,
                "autostart_minimized_migrated_v1": True,
                "manual_start_visible_migrated_v1": True}
    assert not D._migrate_autostart_minimized(settings)
    assert not D._migrate_manual_start_visible(settings)
    assert D._migrate_start_minimized_default(settings)
    assert settings["autostart"] is True
    assert settings["start_minimized"] is True
    assert settings["start_minimized_default_migrated_v2"] is True
    settings["start_minimized"] = False
    assert not D._migrate_start_minimized_default(settings)
    assert settings["start_minimized"] is False


def test_load_settings_persists_one_time_startup_migrations(tmp_path, monkeypatch):
    monkeypatch.setenv("PDFSORTER_HOME", str(tmp_path / "data"))
    D._CONFIG_DIR_CACHE.clear()
    monkeypatch.setattr(D, "_JSON_DIR_CACHE", None)
    monkeypatch.setattr(D, "_JSON_FLYTTAD", False)
    old = dict(D.DEFAULT_SETTINGS)
    old.update({"tray_enabled": False, "close_to_tray": False,
                "minimize_to_tray": False, "autostart": False,
                "start_minimized": False,
                "tray_minimize_migrated_v1": False,
                "autostart_minimized_migrated_v1": False,
                "manual_start_visible_migrated_v1": False,
                "start_minimized_default_migrated_v2": False})
    D.save_settings(old)

    migrated = D.load_settings()
    assert migrated["tray_enabled"] is True
    assert migrated["close_to_tray"] is True
    assert migrated["minimize_to_tray"] is True
    assert migrated["tray_minimize_migrated_v1"] is True
    assert migrated["autostart"] is True
    assert migrated["start_minimized"] is True
    assert migrated["autostart_minimized_migrated_v1"] is True
    assert migrated["manual_start_visible_migrated_v1"] is True
    assert migrated["start_minimized_default_migrated_v2"] is True

    migrated.update({"close_to_tray": False, "minimize_to_tray": False,
                     "autostart": False, "start_minimized": False})
    D.save_settings(migrated)
    later = D.load_settings()
    assert later["close_to_tray"] is False
    assert later["minimize_to_tray"] is False
    assert later["autostart"] is False
    assert later["start_minimized"] is True


def test_app_wires_autostart_sync_and_minimized_start():
    source = (ROOT / "pdfsorter.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    app = next(node for node in tree.body
               if isinstance(node, ast.ClassDef) and node.name == "App")
    init = next(node for node in app.body
                if isinstance(node, ast.FunctionDef) and node.name == "__init__")
    text = ast.unparse(init)
    assert "sync_autostart(vill)" in text
    assert "tray_hidden_start_safe" in text
    assert "hide_window" in text
    assert "root.iconify" in text
    assert "after(150" not in text


def test_minimized_start_is_not_optional_and_has_taskbar_fallback():
    source = (ROOT / "pdfsorter.py").read_text(encoding="utf-8")
    assert '"start_minimized": True' in source
    assert 'cb_startmin.state(["disabled"])' in source
    assert "_startup_taskbar_minimize = True" in source
    assert "minimerar till aktivitetsfältet" in source


def test_legacy_saved_start_setting_cannot_disable_minimized_start():
    source = (ROOT / "pdfsorter_data.py").read_text(encoding="utf-8")
    assert 'clean["start_minimized"] = True' in source
    assert 's["start_minimized"] = True' in source


def test_restart_after_update_stays_minimized_too():
    source = (ROOT / "pdfsorter.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    app = next(node for node in tree.body
               if isinstance(node, ast.ClassDef) and node.name == "App")
    init = next(node for node in app.body
                if isinstance(node, ast.FunctionDef) and node.name == "__init__")
    text = ast.unparse(init)

    assert "if self._restart_after_update" in text
    assert "Appen startas minimerad efter uppdateringen." in text
    assert "self.root = tk.Tk()" in text
    assert "self.root.withdraw()" in text
    assert "_maximize_window(self.root)" not in text
    assert "_maximize_after_map(self.root, event)" in text
    assert "self.root.deiconify()" not in text
    assert "self.root.iconify()" in text


def test_ensure_stdio_streams_recovers_none_under_pythonw(monkeypatch):
    import sys as _sys

    monkeypatch.setattr(_sys, "stdout", None)
    monkeypatch.setattr(_sys, "stderr", None)
    P._ensure_stdio_streams()
    try:
        assert _sys.stdout is not None
        assert _sys.stderr is not None
        _sys.stderr.write("pythonw stderr ok\n")
    finally:
        for stream in (_sys.stdout, _sys.stderr):
            try:
                if stream is not None:
                    stream.close()
            except Exception:
                pass


def test_tray_boot_retry_hides_window_when_tray_recovers(monkeypatch):
    hidden = []
    synced = []
    app = object.__new__(P.App)
    app._quitting = False
    app.visible = False
    app.tray = None
    app._tray_boot_pending = True
    app._tray_boot_attempts = 0
    app.settings = {"tray_enabled": True}
    app._h = lambda *a, **kw: None
    app._sync_tray = lambda: synced.append(True)
    app.hide_window = lambda reason="": hidden.append(reason)

    calls = [0]

    class DelayedTray:
        def __init__(self, _app):
            pass

        def start(self):
            calls[0] += 1
            return calls[0] >= 2

    monkeypatch.setattr(P, "TrayIcon", DelayedTray)
    monkeypatch.setattr(P, "tray_hidden_start_safe", lambda: (True, ""))

    P.App._check_tray_health(app)
    assert app.tray is None and app._tray_boot_pending is True
    P.App._check_tray_health(app)
    assert app.tray is not None and app._tray_boot_pending is False
    assert synced == [True]
    assert hidden == ["systemfält klart efter start"]


def test_duplicate_tray_launch_keeps_existing_instance_minimized():
    source = (ROOT / "pdfsorter.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    main_fn = next(node for node in tree.body
                   if isinstance(node, ast.FunctionDef) and node.name == "main")
    text = ast.unparse(main_fn)
    assert "if args.tray:" in text
    assert "request_show()" in text
