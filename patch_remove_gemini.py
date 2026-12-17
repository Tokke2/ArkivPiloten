import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# Remove Gemini from UI
target_ui = r"""        ai_top = ttk.Frame\(f\)
        ai_top.grid\(row=8, column=0, columnspan=2, sticky="ew", padx=T.PAD, pady=\(20, 4\)\)
        ttk.Label\(ai_top, text="Lokal AI \(Ollama\) & Gemini \(Experimentell\)", style="Head.TLabel"\).pack\(side="left"\)
        ttk.Label\(ai_top, text="   Valfri AI för avancerad dokumentförståelse.", style="Muted.TLabel"\).pack\(side="left"\)
        
        ai_box = ttk.Frame\(f, style="CardInner.TFrame"\)
        ai_box.grid\(row=9, column=0, columnspan=2, sticky="ew", padx=T.PAD, pady=\(0, 20\)\)
        
        ai_controls = ttk.Frame\(ai_box\)
        ai_controls.pack\(fill="x", padx=16, pady=16\)
        
        ttk.Label\(ai_controls, text="Lokal AI \(Ollama\) - maxad säkerhet, offline", font=\("TkDefaultFont", 10, "bold"\)\).grid\(row=0, column=0, sticky="w", pady=\(0, 4\)\)
        ttk.Label\(ai_controls, text="Körs lokalt på din dator. Perfekt för känsliga dokument."\).grid\(row=1, column=0, sticky="w", pady=\(0, 8\)\)
        
        self.btn_ollama_install = ttk.Button\(ai_controls, text="Installera Lokal AI \(Ollama\) automatiskt\.\.\.", command=self._install_ollama\)
        self.btn_ollama_install.grid\(row=2, column=0, sticky="w", pady=\(0, 16\)\)
        
        ttk.Separator\(ai_controls, orient="horizontal"\).grid\(row=3, column=0, columnspan=2, sticky="ew", pady=10\)
        
        ttk.Label\(ai_controls, text="Moln-AI \(Google Gemini\) - blixtsnabb analys", font=\("TkDefaultFont", 10, "bold"\)\).grid\(row=4, column=0, sticky="w", pady=\(0, 4\)\)
        ttk.Label\(ai_controls, text="Kräver internetanslutning. Snabbast för stora dokumentbuntar."\).grid\(row=5, column=0, sticky="w", pady=\(0, 8\)\)
        
        api_frame = ttk.Frame\(ai_controls\)
        api_frame.grid\(row=6, column=0, sticky="w"\)
        ttk.Label\(api_frame, text="API-nyckel:"\).pack\(side="left"\)
        self.var_gemini_api = tk.StringVar\(value=self.settings.get\("gemini_api_key", ""\)\)
        self.var_gemini_api.trace_add\("write", lambda \*_: self._save_gemini_api\(\)\)
        ttk.Entry\(api_frame, textvariable=self.var_gemini_api, width=40, show="\*"\).pack\(side="left", padx=8\)
        ttk.Button\(api_frame, text="Hämta gratis Gemini-nyckel\.\.\.", style="CardLink.TButton", 
                   command=lambda: open_externally\("https://aistudio.google.com/app/apikey"\)\).pack\(side="left"\)"""

new_ui = """        ai_top = ttk.Frame(f)
        ai_top.grid(row=8, column=0, columnspan=2, sticky="ew", padx=T.PAD, pady=(20, 4))
        ttk.Label(ai_top, text="Lokal AI (Ollama) - Experimentell", style="Head.TLabel").pack(side="left")
        ttk.Label(ai_top, text="   Valfri 100% lokal AI för avancerad dokumentförståelse.", style="Muted.TLabel").pack(side="left")
        
        ai_box = ttk.Frame(f, style="CardInner.TFrame")
        ai_box.grid(row=9, column=0, columnspan=2, sticky="ew", padx=T.PAD, pady=(0, 20))
        
        ai_controls = ttk.Frame(ai_box)
        ai_controls.pack(fill="x", padx=16, pady=16)
        
        ttk.Label(ai_controls, text="Lokal AI (Ollama) - maxad säkerhet, offline", font=("TkDefaultFont", 10, "bold")).grid(row=0, column=0, sticky="w", pady=(0, 4))
        ttk.Label(ai_controls, text="Körs lokalt på din dator och din data lämnar aldrig enheten. Perfekt för känsliga dokument.").grid(row=1, column=0, sticky="w", pady=(0, 8))
        
        self.btn_ollama_install = ttk.Button(ai_controls, text="Installera Lokal AI (Ollama) automatiskt...", command=self._install_ollama)
        self.btn_ollama_install.grid(row=2, column=0, sticky="w", pady=(0, 4))"""

code = re.sub(target_ui, new_ui, code)

# Remove _save_gemini_api
target_func = r"""    def _save_gemini_api\(self\) -> None:
        self.settings\["gemini_api_key"\] = self.var_gemini_api.get\(\).strip\(\)
        save_settings\(self.settings\)"""

code = re.sub(target_func, "", code)

with open("pdfsorter.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Gemini removed!")
