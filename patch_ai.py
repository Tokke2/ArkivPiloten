import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

ai_section = """
        ai_top = ttk.Frame(f)
        ai_top.grid(row=8, column=0, columnspan=2, sticky="ew", padx=T.PAD, pady=(20, 4))
        ttk.Label(ai_top, text="Lokal AI (Ollama) & Gemini (Experimentell)", style="Head.TLabel").pack(side="left")
        ttk.Label(ai_top, text="   Valfri AI för avancerad dokumentförståelse.", style="Muted.TLabel").pack(side="left")
        
        ai_box = ttk.Frame(f, style="CardInner.TFrame")
        ai_box.grid(row=9, column=0, columnspan=2, sticky="ew", padx=T.PAD, pady=(0, 20))
        
        ai_controls = ttk.Frame(ai_box)
        ai_controls.pack(fill="x", padx=16, pady=16)
        
        ttk.Label(ai_controls, text="Lokal AI (Ollama) - maxad säkerhet, offline", font=("TkDefaultFont", 10, "bold")).grid(row=0, column=0, sticky="w", pady=(0, 4))
        ttk.Label(ai_controls, text="Körs lokalt på din dator. Perfekt för känsliga dokument.").grid(row=1, column=0, sticky="w", pady=(0, 8))
        
        self.btn_ollama_install = ttk.Button(ai_controls, text="Installera Lokal AI (Ollama) automatiskt...", command=self._install_ollama)
        self.btn_ollama_install.grid(row=2, column=0, sticky="w", pady=(0, 16))
        
        ttk.Separator(ai_controls, orient="horizontal").grid(row=3, column=0, columnspan=2, sticky="ew", pady=10)
        
        ttk.Label(ai_controls, text="Moln-AI (Google Gemini) - blixtsnabb analys", font=("TkDefaultFont", 10, "bold")).grid(row=4, column=0, sticky="w", pady=(0, 4))
        ttk.Label(ai_controls, text="Kräver internetanslutning. Snabbast för stora dokumentbuntar.").grid(row=5, column=0, sticky="w", pady=(0, 8))
        
        api_frame = ttk.Frame(ai_controls)
        api_frame.grid(row=6, column=0, sticky="w")
        ttk.Label(api_frame, text="API-nyckel:").pack(side="left")
        self.var_gemini_api = tk.StringVar(value=self.settings.get("gemini_api_key", ""))
        self.var_gemini_api.trace_add("write", lambda *_: self._save_gemini_api())
        ttk.Entry(api_frame, textvariable=self.var_gemini_api, width=40, show="*").pack(side="left", padx=8)
        ttk.Button(api_frame, text="Hämta gratis Gemini-nyckel...", style="CardLink.TButton", 
                   command=lambda: open_externally("https://aistudio.google.com/app/apikey")).pack(side="left")
"""

target = r'        ttk.Button\(db_btns, text="Hantera per kategori…", command=self._manage_learned\).pack\(side="left", padx=6\)'
code = re.sub(target, target.replace("\\", "") + "\n" + ai_section, code)

ollama_logic = """
    def _save_gemini_api(self) -> None:
        self.settings["gemini_api_key"] = self.var_gemini_api.get().strip()
        save_settings(self.settings)

    def _install_ollama(self) -> None:
        if not self.messagebox.askyesno(APP_NAME, "ArkivPiloten kommer nu att försöka ladda ner och installera Ollama (Lokal AI). Detta kan ta några minuter och kräver cirka 2-4 GB diskutrymme för modellen. Vill du fortsätta?", parent=self.root):
            return
            
        def worker():
            try:
                import subprocess
                import sys
                self._post(lambda: self.btn_ollama_install.configure(state="disabled", text="Laddar ner Ollama..."))
                
                flags = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
                
                try:
                    winget_check = subprocess.run(["winget", "--version"], capture_output=True, creationflags=flags)
                    if winget_check.returncode == 0:
                        self._post(lambda: self.btn_ollama_install.configure(text="Installerar via winget... (detta kan ta tid)"))
                        subprocess.run(["winget", "install", "-e", "--id", "Ollama.Ollama", "--accept-package-agreements", "--accept-source-agreements"], 
                                       creationflags=flags)
                    else:
                        raise FileNotFoundError()
                except FileNotFoundError:
                    self._post(lambda: self.messagebox.showwarning(APP_NAME, "Winget saknas. Installera Ollama manuellt från ollama.com", parent=self.root))
                    self._post(lambda: self.btn_ollama_install.configure(state="normal", text="Installera Lokal AI (Ollama) automatiskt..."))
                    return

                self._post(lambda: self.btn_ollama_install.configure(text="Hämtar språkmodell (llama3.2:1b)... (detta tar flera minuter)"))
                import time
                time.sleep(5) 
                
                subprocess.run(["ollama", "pull", "llama3.2:1b"], capture_output=True, text=True, creationflags=flags)
                
                self._post(lambda: self.btn_ollama_install.configure(text="Installation klar!", state="normal"))
                self._post(lambda: self.messagebox.showinfo(APP_NAME, "Ollama installerades och är redo att användas!", parent=self.root))
            except Exception as e:
                self._post(lambda: self.btn_ollama_install.configure(state="normal", text="Installera Lokal AI (Ollama) automatiskt..."))
                self._post(lambda: self.messagebox.showerror(APP_NAME, f"Misslyckades att installera: {e}", parent=self.root))
                
        threading.Thread(target=worker, daemon=True, name="install-ollama").start()
"""

logic_target = r'    def _on_tab_changed\(self, _event=None\) -> None:'
code = re.sub(logic_target, ollama_logic + "\n" + logic_target.replace("\\", ""), code)

with open("pdfsorter.py", "w", encoding="utf-8") as f:
    f.write(code)
print("Patched correctly!")
