"""Screen geometry is clamped, including the minimum size, on small displays."""
from __future__ import annotations

import re

import pdfsorter as P


class _Window:
    def __init__(self, width: int, height: int):
        self.screen = (width, height)
        self.minimum = None
        self.maximum = None
        self.request = None

    def winfo_screenwidth(self):
        return self.screen[0]

    def winfo_screenheight(self):
        return self.screen[1]

    def minsize(self, width: int, height: int):
        self.minimum = (width, height)

    def maxsize(self, width: int, height: int):
        self.maximum = (width, height)

    def geometry(self, value: str):
        self.request = value


def test_large_requested_window_and_minimum_are_clamped_to_small_screen():
    window = _Window(800, 600)

    P._fit_geometry(window, 1280, 880, 1060, 720)

    match = re.fullmatch(r"(\d+)x(\d+)\+(\d+)\+(\d+)", window.request)
    assert match
    width, height, x, y = map(int, match.groups())
    assert width <= 800 and height <= 600
    assert x >= 0 and y >= 0
    assert window.minimum[0] <= width
    assert window.minimum[1] <= height


def test_geometry_keeps_requested_size_when_display_is_large():
    window = _Window(1920, 1080)

    P._fit_geometry(window, 1280, 880, 1060, 720)

    assert window.request == "1280x880+320+100"
    assert window.minimum == (1060, 720)


def test_window_cannot_be_resized_larger_than_the_screen():
    window = _Window(1920, 1080)

    P._fit_geometry(window, 1440, 960, 760, 600)

    assert window.maximum == (1824, 1008)
    assert window.maximum[0] <= 1920 and window.maximum[1] <= 1080


class _MaximizableWindow(_Window):
    def __init__(self, width: int, height: int, support_zoomed: bool):
        super().__init__(width, height)
        self.support_zoomed = support_zoomed
        self.state_request = None
        self.current_state = "normal"
        self.idle_callback = None

    def state(self, value=None):
        if value is None:
            return self.current_state
        if not self.support_zoomed:
            raise RuntimeError("window manager does not support zoomed state")
        self.state_request = value
        self.current_state = value

    def after_idle(self, callback):
        self.idle_callback = callback

    def attributes(self, *_args):
        raise RuntimeError("zoomed attribute unavailable")


def test_maximize_requests_zoomed_window_state():
    window = _MaximizableWindow(1920, 1080, support_zoomed=True)

    assert P._maximize_window(window)
    assert window.state_request == "zoomed"
    assert window.request is None


def test_maximize_falls_back_to_screen_aligned_geometry():
    window = _MaximizableWindow(1920, 1080, support_zoomed=False)

    assert P._maximize_window(window)
    assert window.request == "1920x1080+0+0"


def test_map_event_retries_maximize_after_window_manager_maps_window():
    window = _MaximizableWindow(1920, 1080, support_zoomed=True)

    P._maximize_after_map(window)

    assert window.state_request is None
    assert window.idle_callback is not None
    window.idle_callback()
    assert window.state_request == "zoomed"


def test_map_event_leaves_minimized_window_and_child_events_alone():
    window = _MaximizableWindow(1920, 1080, support_zoomed=True)
    window.current_state = "iconic"
    P._maximize_after_map(window)
    assert window.idle_callback is None

    window.current_state = "normal"
    child_event = type("Event", (), {"widget": object()})()
    P._maximize_after_map(window, child_event)
    assert window.idle_callback is None


def test_map_event_never_maximizes_when_withdrawn_or_startup_locked():
    window = _MaximizableWindow(1920, 1080, support_zoomed=True)
    window.current_state = "withdrawn"
    P._maximize_after_map(window)
    assert window.idle_callback is None

    # Even if <Map> fired while normal, turning withdrawn/locked before idle
    # runs must prevent zooming the window back onto screen.
    window2 = _MaximizableWindow(1920, 1080, support_zoomed=True)
    window2.current_state = "normal"
    P._maximize_after_map(window2)
    assert window2.idle_callback is not None
    window2._startup_minimized_lock = True
    window2.idle_callback()
    assert window2.state_request is None


def test_fit_geometry_respects_monitor_work_area_and_frame_chrome(monkeypatch):
    class _LiveLikeWindow(_Window):
        def __init__(self):
            super().__init__(3840, 1080)
            self.tk = object()

        def after_idle(self, _cb):
            pass

    # Monitor 2 on right: 1920x1032 work area (taskbar takes bottom 48px), 16x44 chrome.
    monkeypatch.setattr(P, "_monitor_work_area",
                        lambda _w: (1920, 0, 1920, 1032, 16, 44))
    w = _LiveLikeWindow()
    P._fit_geometry(w, 1440, 960, 760, 600)
    match = re.fullmatch(r"(\d+)x(\d+)\+(-?\d+)\+(-?\d+)", w.request)
    assert match
    width, height, x, y = map(int, match.groups())
    assert x >= 1920
    assert x + width + 16 <= 3840
    assert y >= 0
    assert y + height + 44 <= 1032

    # Monitor 2 on left with negative coordinates (-1920..0), small 720p work height.
    monkeypatch.setattr(P, "_monitor_work_area",
                        lambda _w: (-1920, 0, 1280, 672, 16, 44))
    w_left = _LiveLikeWindow()
    P._fit_geometry(w_left, 1440, 960, 760, 600)
    match2 = re.fullmatch(r"(\d+)x(\d+)\+(-?\d+)\+(-?\d+)", w_left.request)
    assert match2
    width2, height2, x2, y2 = map(int, match2.groups())
    assert x2 >= -1920
    assert x2 + width2 + 16 <= -1920 + 1280
    assert y2 >= 0
    assert y2 + height2 + 44 <= 672


def test_clamp_real_window_after_layout_stays_above_taskbar(monkeypatch):
    class _MappedWin:
        def __init__(self):
            self.tk = object()
            self.geom = None
            self.min_sz = (400, 300)
            self.max_sz = (1800, 1000)

        def winfo_exists(self):
            return 1

        def state(self):
            return "normal"

        def update_idletasks(self):
            pass

        def winfo_width(self):
            return 560

        def winfo_height(self):
            return 270

        def winfo_reqwidth(self):
            return 580

        def winfo_reqheight(self):
            return 340

        def winfo_x(self):
            return 2200

        def winfo_y(self):
            return 780  # too close to bottom of 1032 work area

        def winfo_rootx(self):
            return 2208

        def winfo_rooty(self):
            return 812  # top chrome = 32px

        def minsize(self, w=None, h=None):
            if w is None:
                return self.min_sz
            self.min_sz = (w, h)

        def maxsize(self, w, h):
            self.max_sz = (w, h)

        def geometry(self, val):
            self.geom = val

    monkeypatch.setattr(P, "_monitor_work_area",
                        lambda _w: (1920, 0, 1920, 1032, 16, 44))
    win = _MappedWin()
    P._clamp_real_window_after_layout(win)
    match = re.fullmatch(r"(\d+)x(\d+)\+(-?\d+)\+(-?\d+)", win.geom)
    assert match
    width, height, x, y = map(int, match.groups())
    assert width == 580 and height == 340
    assert x >= 1920 and y >= 0
    # Outer bottom (y + height + 40px actual chrome) must stay strictly <= 1032!
    assert y + height + 40 <= 1032


def test_maximize_window_uses_monitor_work_area_on_fallback(monkeypatch):
    window = _MaximizableWindow(1920, 1080, support_zoomed=False)
    monkeypatch.setattr(P, "_monitor_work_area",
                        lambda _w: (1920, 0, 1920, 1032, 16, 44))
    assert P._maximize_window(window)
    assert window.request == "1904x988+1920+0"
