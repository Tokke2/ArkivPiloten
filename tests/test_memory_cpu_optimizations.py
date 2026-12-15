from pathlib import Path
from types import SimpleNamespace
import unicodedata
import re

import pdfsorter as P
import pdfsorter_data as D
import pdfsorter_read as R
import pdfsorter_system as S
import pdfsorter_theme as T


def _ref_normalize(text: str) -> str:
    norm = unicodedata.normalize("NFKC", text or "").casefold()
    return re.sub(r"[\s\u00a0]+", " ", norm).strip()


def test_normalize_fast_path_matches_unicode_reference():
    samples = [
        "",
        "   \t\n  ",
        "Simple ASCII 123-456\r\n  LINE TWO\t",
        "ÅÄÖ åäö é É cafe\u0301 ﬁle\u00a0name",
        "Org.nr:\u00a0556000-0000   BELOPP  1\u00a0250,00 kr\n",
    ]
    for sample in samples:
        assert R.normalize(sample) == _ref_normalize(sample)


def test_extraction_combined_avoids_copy_when_no_extra_fields():
    ext = R.Extraction(path=Path("doc.pdf"), text="Faktura från Acme AB")
    assert ext.combined is ext.text
    ext.text = "Ny text i samma objekt"
    assert ext.combined is ext.text


def test_have_caches_negative_module_lookup_and_tesseract_cache(monkeypatch):
    calls = []
    orig_import = __import__

    def fake_import(name, *args, **kwargs):
        if name == "nonexistent_test_mod_xyz":
            calls.append(name)
            raise ImportError(name)
        return orig_import(name, *args, **kwargs)

    monkeypatch.setattr("builtins.__import__", fake_import)
    R._MOD_MISS_CACHE.clear()
    assert R._have("nonexistent_test_mod_xyz") is False
    assert R._have("nonexistent_test_mod_xyz") is False
    assert len(calls) == 1

    R._MOD_MISS_CACHE.clear()
    which_calls = []
    monkeypatch.setattr(R.shutil, "which", lambda cmd: (which_calls.append(cmd), None)[1])
    R.set_tesseract_path("")
    assert R.tesseract_binary() is None
    assert R.tesseract_binary() is None
    assert len(which_calls) == 1
    R.set_tesseract_path("")
    assert R.tesseract_binary() is None
    assert len(which_calls) == 2


def test_manual_confirmation_count_caches_and_invalidates(tmp_path, monkeypatch):
    monkeypatch.setenv("PDFSORTER_HOME", str(tmp_path))
    D._HIST_MEM["sig"] = None
    D._HIST_MEM["events"] = None
    D._HIST_MEM["manual_counts"] = None
    D.replace_history([
        {"category": "Acme", "decided_by": "user", "source": str(tmp_path / "a.pdf")},
        {"category": "Acme", "decided_by": "user", "source": str(tmp_path / "a.pdf")},
        {"category": "Acme", "decided_by": "auto", "source": str(tmp_path / "b.pdf")},
    ])
    assert D.manual_confirmation_count("Acme") == 1
    # Appending updates signature and invalidates cache.
    D.append_history({
        "category": "Acme", "decided_by": "user",
        "source": str(tmp_path / "c.pdf"),
    })
    assert D.manual_confirmation_count("Acme") == 2


def test_text_cache_trim_to_and_zones_byte_limit(tmp_path):
    cache = P.TextCache()
    cache.configure_limits(low_memory=True)
    assert P._ZONES_CACHE_LIMIT == 32
    assert P._ZONES_CACHE_MAX_BYTES == 3 * 1024 * 1024

    for idx in range(10):
        pdf = tmp_path / f"doc_{idx}.pdf"
        pdf.write_bytes(b"%PDF-1.4\n" + b"x" * 500 + b"\n%%EOF")
        ext = R.Extraction(
            path=pdf,
            text=("Rad\n" * 50) + f"doc_{idx}",
            page_starts=["sida1" * 20],
        )
        cache.put(pdf, ext)

    assert len(cache._data) == 10
    assert cache._bytes > 10 * 200
    evicted = cache.trim_to(3, 10000)
    assert evicted == 7
    assert len(cache._data) == 3

    P._clear_zones_cache()
    P._zones_for("Acme AB\nOrg.nr 556000-0000", "faktura.pdf", "", "")
    assert P._ZONES_CACHE_BYTES > 0
    P.TEXT_CACHE.clear()
    assert P._ZONES_CACHE_BYTES == 0
    assert len(P._ZONES_CACHE) == 0


def test_sort_engine_batch_context_defers_index_writes_and_reuses_hash(tmp_path, monkeypatch):
    monkeypatch.setenv("PDFSORTER_HOME", str(tmp_path / "home"))
    rules = D.Rules({"categories": [{
        "name": "Acme", "folder": "Acme",
        "keywords": [{"text": "Acme", "weight": 1.0}, {"text": "faktura", "weight": 1.0}],
    }]}, tmp_path / "rules.json")
    out_dir = tmp_path / "out"
    out_dir.mkdir()
    engine = P.SortEngine(rules, {
        "output_dir": str(out_dir), "year_subfolder": False, "date_enabled": False,
    })

    writes = []
    orig_write = P._write_json

    def spy_write(path, data):
        writes.append(Path(path).name)
        return orig_write(path, data)

    monkeypatch.setattr(P, "_write_json", spy_write)

    f1 = out_dir / "Acme" / "f1.pdf"
    f2 = out_dir / "Acme" / "f2.pdf"
    f1.parent.mkdir(parents=True, exist_ok=True)
    f1.write_bytes(b"%PDF-1.4\none\n%%EOF")
    f2.write_bytes(b"%PDF-1.4\ntwo\n%%EOF")

    with engine.batch_context():
        engine._remember_content_file(f1, D.sha256_file(f1))
        engine._remember_content_file(f2, D.sha256_file(f2))
        assert "content_fingerprints.json" not in writes
    assert writes.count("content_fingerprints.json") == 1

    # known_hash avoids re-hashing source when _fp already carries verified sha256.
    src = tmp_path / "inbox.pdf"
    src.write_bytes(b"%PDF-1.4\nuniq\n%%EOF")
    src_hash = D.sha256_file(src)
    seen_hash_paths = []
    orig_sha = P.sha256_file

    def spy_sha(path):
        seen_hash_paths.append(Path(path))
        return orig_sha(path)

    monkeypatch.setattr(P, "sha256_file", spy_sha)
    dup, returned_hash = engine._find_content_duplicate(out_dir, src, known_hash=src_hash)
    assert dup is None
    assert returned_hash == src_hash
    assert src not in seen_hash_paths


def test_folder_watcher_iter_pdf_stats_and_is_stable(tmp_path):
    watcher_dir = tmp_path / "in"
    excluded = watcher_dir / "ignored_dir"
    excluded.mkdir(parents=True)
    good = watcher_dir / "a.pdf"
    good.write_bytes(b"%PDF-1.4\n" + b"a" * 500 + b"\n%%EOF")
    (watcher_dir / "~$temp.pdf").write_bytes(b"%PDF-1.4\n%%EOF")
    (watcher_dir / ".hidden.pdf").write_bytes(b"%PDF-1.4\n%%EOF")
    (watcher_dir / "part.pdf.tmp").write_bytes(b"%PDF-1.4\n%%EOF")
    (excluded / "skip.pdf").write_bytes(b"%PDF-1.4\n%%EOF")

    fw = P.FolderWatcher(watcher_dir, lambda _p: None, recursive=True, excludes=(excluded,))
    found = fw._iter_pdf_stats()
    assert [p for _k, p, _st in found] == [good]
    assert P.is_stable(good, seconds=0.0, require_complete=True) is True


def test_app_schedule_tick_adaptive_delay_and_idle_trim():
    app = object.__new__(P.App)
    app.settings = {"schedule_enabled": False}
    app.watcher = None
    app._busy = False
    app._processing_queue = False
    app._schedule_timer_id = None
    scheduled = []
    app.root = SimpleNamespace(
        after=lambda ms, _cb: (scheduled.append(ms), f"id-{len(scheduled)}")[1],
        after_cancel=lambda _tid: None,
    )
    P.App._schedule_tick(app)
    app.settings["schedule_enabled"] = True
    P.App._schedule_tick(app)
    assert scheduled == [120000, 30000]

    # Logbox trim keeps bounded line count without error.
    deletes = []
    app.logbox = SimpleNamespace(
        index=lambda _spec: "1800.0",
        configure=lambda **_kw: None,
        delete=lambda a, b: deletes.append((a, b)),
    )
    P.App._trim_logbox(app)
    assert deletes == [("1.0", "300.0")]
    P.App._trim_idle_memory(app, aggressive=True)


def test_on_archived_file_does_not_pollute_text_cache(tmp_path, monkeypatch):
    out_root = tmp_path / "out"
    ok_file = out_root / "Acme" / "ok.pdf"
    ok_file.parent.mkdir(parents=True)
    ok_file.write_bytes(b"%PDF-1.4\nAcme faktura\n%%EOF")

    rules = D.Rules({"categories": [{
        "name": "Acme", "folder": "Acme",
        "keywords": [{"text": "Acme", "weight": 1.0}],
    }]}, tmp_path / "rules.json")
    ext = R.Extraction(path=ok_file, text="Acme faktura")

    app = object.__new__(P.App)
    app.archive_watcher = SimpleNamespace(running=True)
    app.settings = {"output_dir": str(out_root)}
    app.rules = rules
    app._log_threadsafe = lambda *_a, **_kw: None

    class Engine:
        def analyze(self, path):
            P.TEXT_CACHE.put(path, ext)
            return P.decide(rules, ext, {"learned_matching": False})

    app.engine = Engine()
    P.TEXT_CACHE.clear()
    P.App._on_archived_file(app, ok_file)
    assert P.TEXT_CACHE.get(ok_file) is None


def test_learned_manual_subfolder_indexed_cache_and_invalidation(tmp_path, monkeypatch):
    monkeypatch.setenv("PDFSORTER_HOME", str(tmp_path))
    D._HIST_MEM["sig"] = None
    D._HIST_MEM["events"] = None
    D._HIST_MEM["manual_counts"] = None
    P._SUBFOLDER_HISTORY_INDEX = (None, {})
    D.replace_history([])

    ext = R.Extraction(path=Path("doc.pdf"), text="Acme faktura")
    assert P.learned_manual_subfolder("Acme", ext) == ("", False)
    # Second call reuses the history index without reloading history from disk.
    orig_load = D.load_history
    calls = []
    monkeypatch.setattr(D, "load_history", lambda: (calls.append(1), orig_load())[1])
    assert P.learned_manual_subfolder("Acme", ext) == ("", False)
    assert calls == []


def test_theme_micro_icon_cache_and_system_icon_close(monkeypatch):
    import sys
    import PIL

    closed = []

    class FakeImage:
        def close(self):
            closed.append("closed")

    class FakeImageTk:
        @staticmethod
        def PhotoImage(image, master=None):
            return ("photo", id(image))

    monkeypatch.setitem(sys.modules, "PIL.ImageTk", FakeImageTk)
    monkeypatch.setattr(PIL, "ImageTk", FakeImageTk, raising=False)
    monkeypatch.setattr(T, "micro_icon_image", lambda *a, **kw: FakeImage())
    theme = object.__new__(T.Theme)
    theme.root = object()
    theme.c = dict(P.COLORS)
    theme.scale = 1.0
    theme.px = lambda v: v
    theme._micro_icon_refs = []
    theme._micro_icon_cache = {}

    p1 = T.Theme.micro_icon_photo(theme, "search", size=16)
    p2 = T.Theme.micro_icon_photo(theme, "search", size=16)
    assert p1 is p2
    assert p1 is not None
    assert len(closed) == 1

    monkeypatch.setattr(S, "make_icon_image", lambda *a, **kw: FakeImage())
    photo = S.icon_photoimage(32, active=True)
    assert photo is not None
    assert len(closed) == 2
