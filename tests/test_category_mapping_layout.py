from pathlib import Path

import pdfsorter as P

ROOT = Path(__file__).resolve().parents[1]


def test_category_mapping_has_top_selector_and_three_role_specific_columns():
    source = (ROOT / "pdfsorter.py").read_text(encoding="utf-8")

    assert "self.cat_combo = ttk.Combobox(" in source
    assert "self.category_panes = ttk.Panedwindow(f, orient=\"horizontal\")" in source
    assert "self.category_panes.add(support_card, weight=5)" in source
    assert 'linked_card = T.card(f, "Kopplade mappar")' in source
    assert "self.category_panes.add(linked_card, weight=2)" in source
    assert "self.category_panes.add(folder_card, weight=3)" in source
    assert "self._save_category_pane_layout" in source
    assert "self._restore_category_pane_layout" in source
    assert "select_row = ttk.Frame(catbar" in source
    assert "cat_actions = ttk.Frame(catbar" in source
    assert 'columns=("word", "folder"), show="headings"' in source
    assert 'self.selected_keyword_map_tree.heading("folder", text="KOPPLAD MAPP")' in source
    tab_source = source[source.index("    def _build_cats_tab("):source.index("    def _build_category_settings_window(")]
    assert "Mappnamn:" not in tab_source
    assert "Kategoriinställningar…" in tab_source
    assert 'self.var_cat_select.trace_add(' in source
    assert '"write", lambda *_args: self._on_cat_select()' in source
    assert "self.default_keyword_combo = ttk.Combobox(" in source
    assert "cols = KW_COLUMNS" in source
    assert 'KW_COLUMNS = ("word", "kind", "folder", "std", "weight", "whole", "hits")' in source
    assert '"★" if is_default else ""' in source
    assert '("folder", "MAPP", 12, "w", True)' in source
    assert 'kw["text"], label, keyword_folder_label(cat, kw["text"]),' in source
    assert 'kw.get("hits", 0)))' in source
    assert 'columns=("folder", "words"), show="headings"' in source
    assert 'text="KOPPLADE STÖDORD"' in source
    assert 'values=(folder, ", ".join(mapped) or "—")' in source
    assert 'text="SPARDA STÖDORD"' in source
    assert 'text="SKAPADE MAPPAR"' in source
    assert 'text="+ Skapa mapp…"' in source
    assert 'text="Öppna kopplingsdialog…"' in source
    assert 'left_frame.grid(row=1, column=0' in source
    assert 'right_frame.grid(row=1, column=1' in source
    assert 'dialog.bind("<Control-m>", assign_selected' in source
    assert source.count("_create_category_mapping_folder(cat,") >= 2


def test_mapping_lists_show_only_created_folders_and_saved_support_words():
    source = (ROOT / "pdfsorter.py").read_text(encoding="utf-8")

    assert 'self.subfolder_map_trees = [self.subfolder_map_tree]' in source
    assert 'for map_index in range(3):' not in source
    assert 'tree = trees[index % len(trees)]' not in source
    assert 'words = list(cat["keywords"])' in source
    assert 'self.var_kwsearch' not in source
    assert 'text="Sök stödord"' not in source
    assert 'self.root.bind("<Control-m>", self._cat_map_assign_selected' in source
    assert 'folders.setdefault(value.casefold(), value)' in source
    assert 'mapping.values()' not in source[
        source.index('    def _subfolder_mapping_options('):
        source.index('    def _open_subfolder_keyword_editor(')]


def test_keyboard_action_assigns_multiple_selected_words_to_selected_folder():
    class Tree:
        def __init__(self, selected=(), values=None):
            self.selected = selected
            self.values = values or {}

        def selection(self):
            return self.selected

        def item(self, row, _option):
            return self.values[row]

    class KeywordTree(Tree):
        def set(self, row, _column):
            return self.values[row]

    class Rules:
        def __init__(self):
            self.category = {"subfolder_keyword_map": {}}

        def get(self, _name):
            return self.category

        def save(self):
            pass

    class Label:
        def configure(self, **kwargs):
            self.text = kwargs["text"]

    class Notebook:
        def select(self):
            return "categories"

    app = object.__new__(P.App)
    app.nb = Notebook()
    app.tab_cats = "categories"
    app._selected_cat = lambda: "Supplier"
    app.rules = Rules()
    app.kw_tree = KeywordTree(
        selected=("one", "two"), values={"one": "Invoice", "two": "Amount"})
    app.subfolder_map_trees = [Tree(selected=("folder",), values={
        "folder": ("Invoices",)})]
    app.lbl_subfolder_map_status = Label()
    app._refresh_subfolder_map = lambda: None

    assert P.App._cat_map_assign_selected(app) == "break"
    assert app.rules.category["subfolder_keyword_map"] == {
        "invoice": "Invoices", "amount": "Invoices"}


def test_dragging_support_word_to_folder_saves_mapping():
    class Tree:
        def __init__(self, values=None):
            self.values = values or {}
            self.tags = {}

        def identify_row(self, _y):
            return "word"

        def set(self, row, _column):
            return self.values.get(row, "")

        def selection_set(self, row):
            self.selected = row

        def winfo_rooty(self):
            return 100

        def item(self, row, option=None, **kwargs):
            if "tags" in kwargs:
                self.tags[row] = tuple(kwargs["tags"])
            if option == "tags":
                return self.tags.get(row, ())
            if option == "values":
                return self.values.get(row, ())
            return {"values": self.values.get(row, ()),
                    "tags": self.tags.get(row, ())}

    class Rules:
        def __init__(self):
            self.category = {"subfolder_keyword_map": {}}
            self.saved = 0

        def get(self, _name):
            return self.category

        def save(self):
            self.saved += 1

    class Label:
        def configure(self, **kwargs):
            self.text = kwargs["text"]

    class Root:
        def __init__(self, target):
            self.target = target
            self.options = {}

        def winfo_containing(self, *_coords):
            return self.target

        def configure(self, **kwargs):
            self.options = kwargs

    class Event:
        y = 4
        x_root = 100
        y_root = 115

    app = object.__new__(P.App)
    app.kw_tree = Tree({"word": "Invoice"})
    folder_tree = Tree({"folder": ("Invoices",)})
    folder_tree.identify_row = lambda _y: "folder"
    app.subfolder_map_tree = folder_tree
    app.subfolder_map_trees = [folder_tree]
    app.root = Root(folder_tree)
    app._selected_cat = lambda: "Supplier"
    app.rules = Rules()
    app.lbl_subfolder_map_status = Label()
    app._refresh_subfolder_map = lambda: None

    P.App._cat_map_drag_start(app, Event())
    P.App._cat_map_drag_motion(app, Event())
    assert "_map_drop_target" in folder_tree.tags["folder"]
    assert "Invoice" in app.lbl_subfolder_map_status.text
    assert app.root.options == {"cursor": "hand2"}

    P.App._cat_map_drag_release(app, Event())

    assert app.rules.category["subfolder_keyword_map"] == {"invoice": "Invoices"}
    assert app.rules.saved == 1
    assert folder_tree.tags["folder"] == ()
    assert app.root.options == {"cursor": ""}
    assert "Invoice" in app.lbl_subfolder_map_status.text
    assert "mappen ‘Invoices’" in app.lbl_subfolder_map_status.text


def test_folder_options_deduplicate_created_folders_across_years(tmp_path):
    output = tmp_path / "Archive"
    for year in ("2024", "2025"):
        (output / "Supplier" / year / "Transaktioner" / "Inbetalningar").mkdir(
            parents=True)
    (output / "Supplier" / "2025" / "Utbetalningar").mkdir(parents=True)

    app = object.__new__(P.App)
    app.settings = {"output_dir": str(output)}
    app._category_subfolder_base = lambda _cat: output / "Supplier" / "2026"
    options = P.App._subfolder_mapping_options(app, {"folder": "Supplier"})

    assert options == ["Transaktioner", "Transaktioner/Inbetalningar", "Utbetalningar"]


def test_uncreated_saved_mapping_targets_are_not_shown(tmp_path):
    output = tmp_path / "Archive"
    (output / "Supplier" / "2025").mkdir(parents=True)
    app = object.__new__(P.App)
    app.settings = {"output_dir": str(output)}
    app._category_subfolder_base = lambda _cat: output / "Supplier" / "2026"

    assert P.App._subfolder_mapping_options(app, {
        "folder": "Supplier",
        "subfolder_keyword_map": {"invoice": "NotCreated"},
    }) == []


def test_folder_creation_makes_a_real_directory_under_category_year(tmp_path):
    output = tmp_path / "Archive"
    app = object.__new__(P.App)
    app.settings = {"output_dir": str(output)}
    app._category_subfolder_base = lambda _cat: output / "Supplier" / "2026"

    folder, error = P.App._create_category_mapping_folder(
        app, {"folder": "Supplier"}, "Invoices/Received")

    assert not error
    assert folder == "Invoices/Received"
    assert (output / "Supplier" / "2026" / "Invoices" / "Received").is_dir()

    rejected, error = P.App._create_category_mapping_folder(
        app, {"folder": "Supplier"}, "../outside")
    assert not rejected and error
    assert not (output / "outside").exists()


def test_default_support_word_selector_is_scoped_to_selected_category():
    source = (ROOT / "pdfsorter.py").read_text(encoding="utf-8")

    assert "self.var_default_keyword = tk.StringVar()" in source
    assert "cat[\"default_keyword\"] = word" in source
    assert "self._refresh_subfolder_map()" in source


def test_selecting_support_word_shows_its_saved_folder_in_own_column():
    class KeywordTree:
        def selection(self):
            return ("invoice",)

        def set(self, _row, _column):
            return "Invoice"

    class DetailTree:
        def __init__(self):
            self.rows = []

        def get_children(self):
            return tuple(str(index) for index in range(len(self.rows)))

        def delete(self, _item):
            self.rows.pop(0)

        def insert(self, _parent, _index, values):
            self.rows.append(values)

    class Rules:
        def get(self, _name):
            return {"subfolder_keyword_map": {"invoice": "Invoices/Received"}}

    class Label:
        def configure(self, **kwargs):
            self.text = kwargs["text"]

    app = object.__new__(P.App)
    app.kw_tree = KeywordTree()
    app.selected_keyword_map_tree = DetailTree()
    app.rules = Rules()
    app._selected_cat = lambda: "Supplier"
    app.lbl_subfolder_map_status = Label()

    P.App._cat_map_show_selected_mapping(app)

    assert app.selected_keyword_map_tree.rows == [("Invoice", "Invoices/Received")]
    assert "invoice" in app.lbl_subfolder_map_status.text.casefold()
    assert "Invoices/Received" in app.lbl_subfolder_map_status.text


def test_folder_list_displays_which_saved_words_are_mapped_to_each_folder():
    class Tree:
        def __init__(self):
            self.rows = []

        def get_children(self):
            return ()

        def insert(self, _parent, _index, iid, values):
            self.rows.append((iid, values))

    class Rules:
        def get(self, _name):
            return {
                "keywords": [
                    {"text": "Utbetalningar"}, {"text": "faktura"},
                ],
                "subfolder_keyword_map": {
                    "utbetalningar": "Bank/Utbetalningar",
                    "faktura": "Fakturor",
                },
            }

    class Label:
        def configure(self, **kwargs):
            self.text = kwargs["text"]

    app = object.__new__(P.App)
    app.subfolder_map_tree = Tree()
    app._selected_cat = lambda: "Supplier"
    app.rules = Rules()
    app._subfolder_mapping_options = lambda _cat: [
        "Bank/Utbetalningar", "Fakturor"]
    app.lbl_subfolder_map_status = Label()

    P.App._refresh_subfolder_map(app)

    assert [values for _iid, values in app.subfolder_map_tree.rows] == [
        ("Bank/Utbetalningar", "Utbetalningar"),
        ("Fakturor", "faktura"),
    ]


def test_keyword_folder_label_shows_mapping_or_dash():
    cat = {"subfolder_keyword_map": {"giro": "Kvitton"}}

    assert P.keyword_folder_label(cat, "Giro") == "Kvitton"
    assert P.keyword_folder_label(cat, "lön") == "–"
    assert P.keyword_folder_label({}, "giro") == "–"
    assert P.keyword_folder_label(None, "giro") == "–"
    assert P.keyword_folder_label({"subfolder_keyword_map": ["fel"]}, "giro") == "–"


def test_keyword_view_shows_folder_column_and_keeps_selection():
    class Tree:
        def __init__(self):
            self.rows = {}
            self.selected = ["lon"]

        def get_children(self):
            return list(self.rows)

        def delete(self, row):
            self.rows.pop(row, None)

        def selection(self):
            return list(self.selected)

        def insert(self, _parent, _end, iid=None, tags=(), values=()):
            self.rows[iid] = values

        def exists(self, iid):
            return iid in self.rows

        def selection_add(self, iid):
            if iid not in self.selected:
                self.selected.append(iid)

    class Rules:
        def get(self, _name):
            return {
                "keywords": [{"text": "lon", "weight": 1.0},
                             {"text": "giro", "weight": 2.0}],
                "subfolder_keyword_map": {"giro": "Kvitton"},
            }

    app = object.__new__(P.App)
    app.kw_tree = Tree()
    app.rules = Rules()
    app._selected_cat = lambda: "Bank"
    app._kw_sort = ("word", False)

    P.App._refresh_keyword_view(app)

    assert app.kw_tree.rows["lon"][2] == "–"
    assert app.kw_tree.rows["giro"][2] == "Kvitton"
    assert app.kw_tree.rows["lon"][3] == ""
    assert len(app.kw_tree.rows["lon"]) == 7
    assert app.kw_tree.selected == ["lon"]
