import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# 1. Add translation
t_strings = '"Städa tomma mappar…": "Clean empty folders…",'
t_new = '"Städa tomma mappar…": "Clean empty folders…",\n    "Möblera om arkivet retroaktivt…": "Restructure archive retroactively…",'
code = code.replace(t_strings, t_new)

# 2. Add button
btn_old = """        self.btn_archive_clean = ttk.Button(
            outbox, text="Städa tomma mappar…",
            command=self._open_empty_archive_cleanup)
        self.btn_archive_clean.grid(
            row=4, column=0, columnspan=2, sticky="ew",
            padx=T.INNER, pady=(0, T.INNER))"""

btn_new = """        self.btn_archive_clean = ttk.Button(
            outbox, text="Städa tomma mappar…",
            command=self._open_empty_archive_cleanup)
        self.btn_archive_clean.grid(
            row=4, column=0, columnspan=2, sticky="ew",
            padx=T.INNER, pady=(0, 4))
        self.btn_archive_restructure = ttk.Button(
            outbox, text="Möblera om arkivet retroaktivt…",
            command=self._open_archive_restructure)
        self.btn_archive_restructure.grid(
            row=5, column=0, columnspan=2, sticky="ew",
            padx=T.INNER, pady=(0, T.INNER))"""
code = code.replace(btn_old, btn_new)

# 3. Add function `_open_archive_restructure` BEFORE `def _open_archive_search(self) -> None:`
target_marker = '    def _open_archive_search(self) -> None:'

restructure_func = """    def _open_archive_restructure(self, parent: Any = None) -> None:
        root_dir_str = self.settings.get("output_dir", "")
        if not root_dir_str or not Path(root_dir_str).is_dir():
            self.messagebox.showinfo(
                APP_NAME, "Välj först en giltig arkivmapp på fliken Start.",
                parent=parent or self.root)
            return
        root_dir = Path(root_dir_str)
        tk, ttk = self.tk, self.ttk
        english = self.settings.get("ui_language", "sv") == "en"
        text_for = lambda sv, en: en if english else sv
        win = tk.Toplevel(parent or self.root)
        win._icon_ref = brand_window(win)
        win.title(text_for("Möblera om arkivet retroaktivt",
                           "Restructure archive retroactively"))
        win.transient(parent or self.root)
        _fit_geometry(win, 620, 350, 520, 250)
        try:
            win.configure(background=self.C["bg"])
            win.after(80, lambda: dark_titlebar(win, bool(self.theme.dark)))
        except Exception:
            pass
        win.columnconfigure(0, weight=1)
        win.rowconfigure(1, weight=1)

        header = ttk.Frame(win, style="CardInner.TFrame")
        header.grid(row=0, column=0, sticky="ew", padx=16, pady=(14, 4))
        header.columnconfigure(0, weight=1)
        ttk.Label(header, text=text_for("Möblera om arkivet retroaktivt",
                                        "Restructure archive retroactively"),
                  style="CardTitle.TLabel").grid(row=0, column=0, sticky="w")
        status = ttk.Label(
            header,
            text=text_for(
                "Detta går igenom alla PDF:er i utmappen och flyttar dem till rätt plats "
                "enligt dina nuvarande regler (kategorier, år och undermappar).",
                "This scans all PDFs in the archive and moves them to their correct "
                "paths according to your current rules (categories, years and subfolders)."),
            style="CardMuted.TLabel", wraplength=540, justify="left")
        status.grid(row=1, column=0, sticky="w", pady=(4, 0))

        prog = ttk.Progressbar(win, orient="horizontal", mode="determinate")
        prog.grid(row=1, column=0, sticky="ew", padx=16, pady=20)

        actions = ttk.Frame(win, style="TFrame")
        actions.grid(row=2, column=0, sticky="ew", padx=16, pady=(0, 12))
        btn_start = ttk.Button(
            actions, text=text_for("Starta omorganisering", "Start restructure"),
            style="Accent.TButton")
        btn_start.pack(side="left")
        btn_close = ttk.Button(actions, text=text_for("Stäng", "Close"),
                               command=win.destroy)
        btn_close.pack(side="right")

        def worker() -> None:
            try:
                files = [p for p in root_dir.rglob("*.pdf") if p.is_file()]
                total = len(files)
                self._post(lambda: prog.configure(maximum=total))
                moved = 0
                for i, path in enumerate(files):
                    if not win.winfo_exists():
                        return
                    self._post(lambda i=i, name=path.name: (
                        prog.configure(value=i),
                        status.configure(text=text_for(f"Bearbetar {i}/{total}: {name}",
                                                       f"Processing {i}/{total}: {name}"))
                    ))
                    
                    try:
                        relative = path.resolve().relative_to(root_dir.resolve())
                        if len(relative.parts) < 2:
                            continue
                        current_folder = relative.parts[0]
                        current_categories = [cat for cat in self.rules.categories
                                              if safe_folder_name(cat.get("folder", cat["name"]))
                                              == current_folder]
                        if len(current_categories) != 1:
                            continue
                        current_cat = current_categories[0]
                        if not current_cat.get("enabled", True):
                            continue
                        
                        # We use fast analysis (cache hits if available, or just PyMuPDF)
                        decision = self.engine.analyze(path)
                        if decision.status in {"ignored", "error"}:
                            continue
                        
                        target_category = current_cat["name"]
                        mapped_sub, has_mapping = match_subfolder_keyword(
                            self.rules, target_category, decision.extraction)
                        template_sub, has_template = match_subfolder_template(
                            self.rules, target_category, decision.extraction)
                        _learned_sub, has_learned_types = learned_manual_subfolder(
                            target_category, decision.extraction)
                        
                        if has_mapping and mapped_sub:
                            expected, error = self.engine.destination_for(
                                decision, target_category, mapped_sub)
                        elif has_template and template_sub:
                            expected, error = self.engine.destination_for(
                                decision, target_category, template_sub)
                        elif has_learned_types and _learned_sub:
                            expected, error = self.engine.destination_for(
                                decision, target_category, _learned_sub)
                        else:
                            expected, error = self.engine.destination_for(
                                decision, target_category, automatic=True)
                        
                        if expected and not error:
                            try:
                                if os.path.normcase(os.path.abspath(str(expected))) != os.path.normcase(os.path.abspath(str(path))):
                                    expected.parent.mkdir(parents=True, exist_ok=True)
                                    shutil.move(str(path), str(expected))
                                    moved += 1
                            except OSError:
                                pass
                    except Exception:
                        pass
                
                self._post(lambda: (
                    prog.configure(value=total),
                    status.configure(text=text_for(f"Klar! Flyttade om {moved} av {total} filer.\\nKlicka nu på 'Städa tomma mappar…'.",
                                                   f"Done! Reorganized {moved} of {total} files.\\nYou should now click 'Clean empty folders…'.")),
                    btn_start.configure(state="disabled")
                ))
            except Exception as exc:
                self._post(lambda e=exc: status.configure(text=f"Fel: {e}"))
                
        def start_restructure() -> None:
            btn_start.configure(state="disabled")
            threading.Thread(target=worker, daemon=True, name="arkiv-restructure").start()
            
        btn_start.configure(command=start_restructure)

"""

code = code.replace(target_marker, restructure_func + target_marker)

with open("pdfsorter.py", "w", encoding="utf-8") as f:
    f.write(code)
print("Restructure correctly patched!")
