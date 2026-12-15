from __future__ import annotations

import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pdfsorter_read as R


def test_ocr_reconstructs_lines_and_paragraphs():
    data = {
        "text": ["INVOICE", "number", "1042", "Northwind", "Services"],
        "conf": ["91", "88", "96", "89", "92"],
        "block_num": [1, 1, 1, 2, 2],
        "par_num": [1, 1, 1, 1, 1],
        "line_num": [1, 1, 1, 1, 1],
        "word_num": [1, 2, 3, 1, 2],
    }

    class FakeTesseract:
        Output = SimpleNamespace(DICT="dict")

        @staticmethod
        def image_to_data(_image, **_kwargs):
            return data

        @staticmethod
        def image_to_string(_image, **_kwargs):
            raise AssertionError("text fallback should not be used")

    confidence, text = R._ocr_pass(None, "eng", "--psm 3", FakeTesseract)
    assert confidence == 91.2
    assert text == "INVOICE number 1042\n\nNorthwind Services"


def test_review_dialog_opens_long_ocr_details_separately():
    source = (ROOT / "pdfsorter.py").read_text(encoding="utf-8")
    assert 'text="Visa resultat per sida…"' in source
    assert '"\\n\\n".join(details)' in source
    assert "def _show_ocr_details(self)" in source


def test_review_dialog_places_keywords_left_and_decision_controls_right():
    source = (ROOT / "pdfsorter.py").read_text(encoding="utf-8")
    assert "self._all.columnconfigure(0, weight=1, uniform=\"review-columns\")" in source
    assert "head.grid(row=0, column=1" in source
    assert "box.grid(row=0, column=0, rowspan=row_end" in source
    assert "catbox.grid(row=row_box, column=1" in source
    assert "_fit_geometry(self.win, 1440, 960, 760, 600)" in source
    assert "wide = self._outer.winfo_width() >= 760" in source
    assert "columnspan=2" in source
    assert "height = max(140, min(440, self.win.winfo_height() - 420))" in source
    assert "command=self._outer.yview" in source


def test_review_dialog_keyword_rows_wrap_without_horizontal_clipping():
    import pdfsorter as P

    class _Widget:
        def __init__(self, *_a, **kw):
            self.kw = dict(kw)

        def winfo_children(self):
            return []

        def columnconfigure(self, *_a, **_kw):
            pass

        def grid(self, **_kw):
            pass

        def grid_propagate(self, _v):
            pass

        def place(self, **_kw):
            pass

        def bind(self, *_a, **_kw):
            pass

        def configure(self, **kw):
            self.kw.update(kw)

    class _Var:
        def __init__(self, value=False):
            self.val = value

        def get(self):
            return self.val

        def set(self, val):
            self.val = val

    dlg = object.__new__(P.ReviewDialog)
    dlg.inner = _Widget()
    dlg.vars = []
    dlg.theme = None
    dlg.C = {"surface_sunk": "#eeeeee", "accent": "#1155aa"}
    dlg._canvas = SimpleNamespace(winfo_width=lambda: 560)
    dlg.win = SimpleNamespace(_fitted_size=(1280, 860))
    dlg._review_two_columns = True
    dlg.rules = SimpleNamespace(keyword_owners=lambda _t: ["Bilrutan"])
    dlg.candidates = [
        SimpleNamespace(
            display="INSATTNINGSUPPGIFT BANKGIROBETALNINGAR",
            text="insattningsuppgift bankgirobetalningar",
            label="versaler",
            count=1,
            score=4.2,
        ),
        SimpleNamespace(
            display="556736-8732",
            text="556736-8732",
            label="bankgiro/plusgiro",
            count=2,
            score=3.1,
        ),
    ]
    dlg.tk = SimpleNamespace(BooleanVar=_Var, Frame=_Widget)
    dlg.ttk = SimpleNamespace(
        Checkbutton=_Widget, Label=_Widget, Button=_Widget)

    P.ReviewDialog._build_rows(dlg)

    assert len(dlg._kw_title_labels) == 2
    assert len(dlg._kw_note_labels) == 2
    assert dlg._kw_has_rule_btn is True
    for t_lbl, n_lbl in zip(dlg._kw_title_labels, dlg._kw_note_labels):
        t_wrap = int(t_lbl.kw.get("wraplength", 0))
        n_wrap = int(n_lbl.kw.get("wraplength", 0))
        assert t_wrap >= 90 and n_wrap >= 90
        # Total wrapped text + checkbox + bar + Regel button stays inside 560px.
        assert t_wrap + n_wrap + 28 + P.BAR_WIDTH + 14 + 80 <= 560


def test_all_dialogs_use_adaptive_fit_geometry_and_responsive_wrapping():
    source = (ROOT / "pdfsorter.py").read_text(encoding="utf-8")
    assert "_fit_geometry(dialog, 860, 660, 520, 380)" in source
    assert "_fit_geometry(dialog, 560, 320, 440, 260)" in source
    assert 'sticky="nw",\n                    padx=0, pady=(6, 0)' in source
    assert "_fit_geometry(dialog, 780, 510, 620, 420)" in source
