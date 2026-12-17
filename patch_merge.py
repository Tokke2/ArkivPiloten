import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# 1. Add context menu binding to q_tree
bind_target = 'self.q_tree.bind("<Double-1>", lambda e: self._process_queue(self._queue_index()))'
bind_new = bind_target + '\n        self.q_tree.bind("<Button-3>", self._q_menu)'
code = code.replace(bind_target, bind_new)

# 2. Add _q_menu and _merge_queued_files methods
queue_methods_marker = 'def _toggle_review_auto_advance(self) -> None:'
queue_methods_new = """    def _q_menu(self, event) -> None:
        sel = self.q_tree.selection()
        if not sel:
            # Maybe select row under cursor if nothing is selected
            item = self.q_tree.identify_row(event.y)
            if item:
                self.q_tree.selection_set(item)
                sel = (item,)
            else:
                return

        menu = self.tk.Menu(self.root, tearoff=0)
        if len(sel) > 1:
            menu.add_command(label="Häfta ihop valda filer (PDF)…",
                             command=self._merge_queued_files)
        else:
            menu.add_command(label="Granska fil…",
                             command=lambda: self._process_queue(self._queue_index()))
            menu.add_separator()
            menu.add_command(label="Öppna fil",
                             command=lambda: open_externally(self.queue[self._queue_index(sel[0])].path))
            
        menu.tk_popup(event.x_root, event.y_root)

    def _merge_queued_files(self) -> None:
        sel = self.q_tree.selection()
        if len(sel) < 2:
            return
        
        indices = sorted([self.q_tree.index(s) for s in sel])
        decisions = [self.queue[i] for i in indices]
        paths = [d.path for d in decisions]
        
        if not self.messagebox.askyesno(
                APP_NAME,
                f"Vill du häfta ihop de {len(paths)} valda filerna till en enda PDF?\\n\\n"
                "Ordningen blir den som filerna har i listan. Den översta filen uppdateras "
                "med alla sidor och de andra filerna raderas permanent.",
                parent=self.root):
            return
            
        try:
            import pypdf
            merger = pypdf.PdfWriter()
            for p in paths:
                merger.append(str(p))
            
            first_path = paths[0]
            tmp_path = first_path.with_suffix(".pdf.tmp")
            with open(tmp_path, "wb") as fh:
                merger.write(fh)
            merger.close()
            
            tmp_path.replace(first_path)
            for p in paths[1:]:
                try:
                    p.unlink()
                except OSError:
                    pass
            
            TEXT_CACHE.forget(first_path)
            
            for i in reversed(indices[1:]):
                self.queue.pop(i)
                if i < len(paths):
                    self._queued_paths.discard(str(paths[i]))
                
            self.queue[indices[0]] = self.engine.analyze(first_path)
            
            self._log(f"Häftade ihop {len(paths)} filer till {first_path.name}.", "ok")
            self._refresh_queue()
        except Exception as exc:
            self._fel(exc, "häfta ihop filer")

    def _toggle_review_auto_advance(self) -> None:"""

code = code.replace(queue_methods_marker, queue_methods_new)

with open("pdfsorter.py", "w", encoding="utf-8") as f:
    f.write(code)
print("Merge patched!")
