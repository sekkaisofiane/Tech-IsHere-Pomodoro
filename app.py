"""GUI for Tech Is Here Pomodoro."""
from __future__ import annotations
import sys, os
from pathlib import Path
import csv, datetime as dt
import tkinter as tk
from tkinter import filedialog, messagebox

# Import des modules internes sans utilisation d'import relatifs
from config import load_config, save_config, PomodoroSettings, PomodoroStats
from sound import play_notification
from timer_logic import PomodoroTimer, TimerMode
from version import __version__

class PomodoroApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Tech Is Here Pomodoro")
        self.geometry("420x520")
        self.resizable(True, True)
        self.minsize(420, 520)  # Taille minimale pour éviter que l'interface soit trop petite

        # Charger l'icône de la fenêtre depuis les assets
        # Support à la fois l'exécution normale et le mode PyInstaller (frozen)
        if getattr(sys, 'frozen', False):
            base_path = sys._MEIPASS  # chemin temporaire de l'exécutable PyInstaller
        else:
            base_path = os.path.dirname(os.path.abspath(__file__))
        # Essayer d'abord app.ico, puis icon_timer.png comme fallback
        icon_path = os.path.join(base_path, "assets", "app.ico")
        try:
            self.iconphoto(False, tk.PhotoImage(file=icon_path))  # Appliquer l'icône à la fenêtre
        except Exception:
            # Fallback vers icon_timer.png si app.ico ne fonctionne pas
            try:
                icon_path = os.path.join(base_path, "assets", "icon_timer.png")
                self.iconphoto(False, tk.PhotoImage(file=icon_path))
            except Exception:
                # En cas d'erreur de chargement de l'icône, on ignore pour ne pas bloquer l'appli
                pass

        cfg = load_config()
        self.settings: PomodoroSettings = cfg["settings"]
        self.stats: PomodoroStats = cfg["stats"]
        self.always_on_top = False
        self.current_language: str = "FR"  # Langue par défaut

        self._build_widgets()
        self.timer = PomodoroTimer(
            settings=self.settings,
            stats=self.stats,
            on_tick=self._on_tick,
            on_cycle_complete=self._on_cycle_complete,
        )
        self._on_tick(self.timer.remaining_seconds, self.timer.mode)

        self.bind_all("<space>", lambda _: self._toggle_start_pause())
        self.bind_all("<Control-r>", lambda _: self._reset())
        self.bind_all("<Control-s>", lambda _: self._skip())
        self.bind_all("<Control-t>", lambda _: self._toggle_always_on_top())
        self.bind_all("<Control-i>", lambda _: self._import_session())
        self.bind_all("<Control-Shift-R>", lambda _: self._reset_session())

        # Timer pour mise à jour automatique du thème
        self.theme_timer_id = None
        self._schedule_theme_update()

        self.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build_widgets(self) -> None:
        # Labels principaux avec style amélioré
        self.mode_label = tk.Label(self, text="", font=("Helvetica", 20, "bold"), fg="#495057")
        self.mode_label.pack(pady=15)

        # Cadre pour le timer avec style
        self.timer_frame = tk.Frame(self, bg="#e9ecef", relief="sunken", bd=3)
        self.timer_frame.pack(pady=15, padx=20, fill="x")

        self.time_label = tk.Label(self.timer_frame, text="", font=("Helvetica", 48, "bold"),
                                   fg="#dc3545", bg="#e9ecef")
        self.time_label.pack(pady=15)

        self.cycles_label = tk.Label(self, text="", font=("Helvetica", 12, "italic"), fg="#6c757d")
        self.cycles_label.pack(pady=8)

        # Informations sur les fonctionnalités avec style amélioré
        self.info_label = tk.Label(self, text="🍅 Tech Is Here Pomodoro v1.1.0",
                                  font=("Helvetica", 10, "bold"), fg="#2E8B57")
        self.info_label.pack(pady=3)

        # Sous-informations avec style
        self.sub_info_label = tk.Label(self, text="25min travail + 5min pause | 15min pause longue après 4 cycles",
                                      font=("Helvetica", 8), fg="#666666")
        self.sub_info_label.pack(pady=1)

        # Section d'aide avec les raccourcis - plus compact et stylé
        self.help_frame = tk.Frame(self, bg="#f8f9fa", relief="ridge", bd=1)
        self.help_frame.pack(pady=8, padx=15, fill="x")

        self.shortcuts_label = tk.Label(self.help_frame,
                                       text="⚡ Raccourcis: Espace=Démarrer/Pause • Ctrl+R=Reset • Ctrl+S=Skip • Ctrl+I=Import • Ctrl+Shift+R=Reset Session • Ctrl+T=Always on Top",
                                       font=("Helvetica", 8), fg="#495057", bg="#f8f9fa", wraplength=360, justify="center")
        self.shortcuts_label.pack(pady=3)
        # Cadre pour les boutons principaux avec style
        self.buttons_frame = tk.Frame(self, bg="#f8f9fa")
        self.buttons_frame.pack(pady=10)

        # Boutons avec style moderne
        self.start_pause_button = tk.Button(self.buttons_frame, text="Start", command=self._toggle_start_pause,
                                           width=12, font=("Helvetica", 10, "bold"),
                                           bg="#28a745", fg="white", relief="raised", bd=3)
        self.start_pause_button.grid(row=0, column=0, padx=8, pady=5)

        self.reset_button = tk.Button(self.buttons_frame, text="Reset", command=self._reset,
                                     width=10, font=("Helvetica", 9),
                                     bg="#dc3545", fg="white", relief="raised", bd=2)
        self.reset_button.grid(row=0, column=1, padx=8, pady=5)

        self.skip_button = tk.Button(self.buttons_frame, text="Skip", command=self._skip,
                                    width=10, font=("Helvetica", 9),
                                    bg="#ffc107", fg="black", relief="raised", bd=2)
        self.skip_button.grid(row=0, column=2, padx=8, pady=5)

        # Boutons secondaires avec style différent
        self.secondary_buttons_frame = tk.Frame(self, bg="#f8f9fa")
        self.secondary_buttons_frame.pack(pady=5)

        self.import_button = tk.Button(self.secondary_buttons_frame, text="Import Session", command=self._import_session,
                                     width=18, font=("Helvetica", 9),
                                     bg="#17a2b8", fg="white", relief="raised", bd=2)
        self.import_button.grid(row=0, column=0, padx=5, pady=3)

        self.reset_session_button = tk.Button(self.secondary_buttons_frame, text="Reset Session", command=self._reset_session,
                                            width=18, font=("Helvetica", 9),
                                            bg="#fd7e14", fg="white", relief="raised", bd=2)
        self.reset_session_button.grid(row=0, column=1, padx=5, pady=3)

        # Cadre supérieur stylé pour les contrôles
        self.top_frame = tk.Frame(self, bg="#e9ecef", relief="raised", bd=1)
        self.top_frame.pack(pady=12, padx=10, fill="x")

        # Bouton de langue stylé
        self.language_button = tk.Button(self.top_frame, text="EN", command=self._toggle_language,
                                         width=5, font=("Helvetica", 9, "bold"),
                                         bg="#6c757d", fg="white", relief="raised", bd=2)
        self.language_button.pack(side="left", padx=8, pady=6)

        # Bouton always on top stylé (cliquable)
        self.always_on_top_indicator = tk.Button(self.top_frame, text="🔓", command=self._toggle_always_on_top,
                                                 font=("Helvetica", 16), relief="flat",
                                                 bg="#e9ecef", fg="#495057", bd=0,
                                                 highlightthickness=0, activebackground="#e9ecef")
        self.always_on_top_indicator.pack(side="right", padx=8, pady=6)
        menubar = tk.Menu(self)
        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="Import Session", command=self._import_session)
        filemenu.add_command(label="Export Stats as CSV", command=self._export_stats)
        filemenu.add_separator()
        filemenu.add_command(label="Reset Session", command=self._reset_session)
        filemenu.add_separator()
        filemenu.add_command(label="Exit", command=self._on_close)
        menubar.add_cascade(label="File", menu=filemenu)
        self.config(menu=menubar)

        # Appliquer le thème après la création de tous les widgets
        self._apply_theme()

    def _apply_theme(self) -> None:
        hour = dt.datetime.now().hour
        if 7 <= hour <= 18:
            # Thème jour - couleurs modernes et apaisantes
            self.bg_color = "#f8f9fa"
            self.secondary_bg = "#e9ecef"
            self.accent_color = "#28a745"
            self.text_color = "#495057"
            self.timer_bg = "#e9ecef"
            self.timer_text = "#dc3545"
        else:
            # Thème nuit - couleurs sombres mais lisibles
            self.bg_color = "#212529"
            self.secondary_bg = "#343a40"
            self.accent_color = "#17a2b8"
            self.text_color = "#f8f9fa"
            self.timer_bg = "#212529"
            self.timer_text = "#ffc107"

        self.configure(bg=self.bg_color)
        self.default_fg = self.text_color

        # Appliquer les couleurs aux éléments existants
        self._update_colors()

    def _update_colors(self) -> None:
        """Met à jour les couleurs de tous les éléments."""
        # Fond du cadre d'aide
        self.help_frame.configure(bg=self.secondary_bg)
        self.shortcuts_label.configure(bg=self.secondary_bg, fg=self.text_color)

        # Fond du cadre supérieur
        self.top_frame.configure(bg=self.secondary_bg)
        self.always_on_top_indicator.configure(bg=self.secondary_bg, activebackground=self.secondary_bg)

        # Fond des cadres de boutons
        self.buttons_frame.configure(bg=self.bg_color)
        self.secondary_buttons_frame.configure(bg=self.bg_color)

        # Fond du cadre du timer
        self.timer_frame.configure(bg=self.timer_bg)
        self.time_label.configure(bg=self.timer_bg, fg=self.timer_text)

        # Couleurs du texte
        self.mode_label.configure(fg=self.text_color)
        self.cycles_label.configure(fg=self.text_color)
        self.info_label.configure(fg=self.accent_color)

    def _toggle_start_pause(self) -> None:
        if self.timer.running:
            self.timer.pause()
            self.start_pause_button.config(text="Start")
        else:
            self.timer.start()
            self.start_pause_button.config(text="Pause")

    def _reset(self) -> None:
        self.timer.reset()
        self.start_pause_button.config(text="Start")

    def _skip(self) -> None:
        self.timer.skip()
        self.start_pause_button.config(text="Start")

    def _toggle_always_on_top(self) -> None:
        self.always_on_top = not self.always_on_top
        self.attributes("-topmost", self.always_on_top)
        # Mettre à jour l'indicateur visuel
        if self.always_on_top:
            self.always_on_top_indicator.config(text="🔒")
        else:
            self.always_on_top_indicator.config(text="🔓")

    def _toggle_language(self) -> None:
        """Toggle between French and English interface."""
        if self.current_language == "FR":
            self.current_language = "EN"
            self.language_button.config(text="FR")
            self._update_interface_language("EN")
        else:
            self.current_language = "FR"
            self.language_button.config(text="EN")
            self._update_interface_language("FR")

    def _update_interface_language(self, language: str) -> None:
        """Update interface text based on selected language."""
        if language == "EN":
            # English translations
            self.start_pause_button.config(text="Start" if not self.timer.running else "Pause")
            self.reset_button.config(text="Reset")
            self.skip_button.config(text="Skip")
            self.import_button.config(text="Import Session")
            self.reset_session_button.config(text="Reset Session")
            self.shortcuts_label.config(text="⚡ Shortcuts: Space=Start/Pause | Ctrl+R=Reset | Ctrl+S=Skip | Ctrl+I=Import | Ctrl+Shift+R=Reset Session | Ctrl+T=Always on Top")
        else:
            # French translations
            self.start_pause_button.config(text="Démarrer" if not self.timer.running else "Pause")
            self.reset_button.config(text="Réinitialiser")
            self.skip_button.config(text="Passer")
            self.import_button.config(text="Importer Session")
            self.reset_session_button.config(text="Réinitialiser Session")
            self.shortcuts_label.config(text="⚡ Raccourcis: Espace=Démarrer/Pause | Ctrl+R=Reset | Ctrl+S=Skip | Ctrl+I=Import | Ctrl+Shift+R=Reset Session | Ctrl+T=Toujours Visible")

    def _on_tick(self, remaining: int, mode: TimerMode) -> None:
        mins, secs = divmod(max(remaining, 0), 60)
        self.time_label.config(text=f"{mins:02d}:{secs:02d}")
        self.mode_label.config(text=mode.value)
        self.cycles_label.config(text=f"Completed cycles: {self.stats.completed_cycles}")

    def _on_cycle_complete(self, mode: TimerMode) -> None:
        play_notification(self.settings.enable_sound)

    def _export_stats(self) -> None:
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv"), ("All Files", "*.*")],
            initialfile="pomodoro_stats.csv",
        )
        if filename:
            try:
                with open(filename, "w", newline="", encoding="utf-8") as f:
                    import csv as _csv
                    w = _csv.writer(f)
                    w.writerow(["Completed Cycles"])
                    w.writerow([self.stats.completed_cycles])
                if self.current_language == "EN":
                    messagebox.showinfo("Export Successful", f"Statistics exported to {Path(filename).name}")
                else:
                    messagebox.showinfo("Export Réussi", f"Statistiques exportées vers {Path(filename).name}")
            except Exception as exc:
                if self.current_language == "EN":
                    messagebox.showerror("Export Failed", str(exc))
                else:
                    messagebox.showerror("Échec Export", str(exc))

    def _import_session(self) -> None:
        """Import session data from CSV file."""
        filename = filedialog.askopenfilename(
            defaultextension=".csv",
            filetypes=[
                ("CSV Files", "*.csv"),
                ("Excel Files", "*.xlsx"),
                ("All Files", "*.*")
            ],
            title="Import Pomodoro Session Data"
        )
        if filename:
            try:
                if filename.lower().endswith('.csv'):
                    # Import from CSV
                    with open(filename, "r", encoding="utf-8") as f:
                        import csv
                        reader = csv.DictReader(f)
                        for row in reader:
                            # Expected format: Date,Work_Duration,Short_Break,Long_Break,Cycles_Completed
                            if 'Cycles_Completed' in row:
                                self.stats.completed_cycles = int(row['Cycles_Completed'])
                                break
                elif filename.lower().endswith('.xlsx'):
                    # Import from Excel (would need pandas or openpyxl)
                    if self.current_language == "EN":
                        messagebox.showinfo("Info", "Excel import requires additional libraries (pandas/openpyxl)")
                    else:
                        messagebox.showinfo("Info", "L'import Excel nécessite des bibliothèques supplémentaires (pandas/openpyxl)")
                    return

                self._on_tick(self.timer.remaining_seconds, self.timer.mode)
                if self.current_language == "EN":
                    messagebox.showinfo("Import Successful", f"Session data imported from {Path(filename).name}")
                else:
                    messagebox.showinfo("Import Réussi", f"Données de session importées depuis {Path(filename).name}")
            except Exception as exc:
                if self.current_language == "EN":
                    messagebox.showerror("Import Failed", f"Error importing file: {str(exc)}")
                else:
                    messagebox.showerror("Échec Import", f"Erreur lors de l'import du fichier: {str(exc)}")

    def _reset_session(self) -> None:
        """Reset session statistics and timer."""
        if self.current_language == "EN":
            title = "Reset Session"
            message = "Are you sure you want to reset the session?\nThis will clear all completed cycles and reset the timer."
            success_msg = "Session has been reset successfully."
        else:
            title = "Réinitialiser Session"
            message = "Êtes-vous sûr de vouloir réinitialiser la session?\nCela effacera tous les cycles complétés et réinitialisera le timer."
            success_msg = "La session a été réinitialisée avec succès."

        if messagebox.askyesno(title, message):
            self.stats.completed_cycles = 0
            self.timer.reset()
            self.start_pause_button.config(text="Start" if self.current_language == "EN" else "Démarrer")
            self._on_tick(self.timer.remaining_seconds, self.timer.mode)
            messagebox.showinfo(title, success_msg)

    def _schedule_theme_update(self) -> None:
        """Planifie la mise à jour automatique du thème."""
        # Annule le timer précédent s'il existe
        if self.theme_timer_id:
            self.after_cancel(self.theme_timer_id)

        # Planifie la prochaine mise à jour à la prochaine heure pile
        now = dt.datetime.now()
        next_hour = (now + dt.timedelta(hours=1)).replace(minute=0, second=0, microsecond=0)
        seconds_until_next_hour = (next_hour - now).total_seconds() * 1000  # Convertir en millisecondes

        self.theme_timer_id = self.after(int(seconds_until_next_hour), self._check_theme_update)

    def _check_theme_update(self) -> None:
        """Vérifie et met à jour le thème si nécessaire."""
        current_hour = dt.datetime.now().hour
        if (7 <= current_hour <= 18) and (self.bg_color != "#f8f9fa"):
            self._apply_theme()
        elif (current_hour < 7 or current_hour > 18) and (self.bg_color != "#212529"):
            self._apply_theme()

        # Replanifie pour la prochaine heure
        self._schedule_theme_update()

    def _on_close(self) -> None:
        # Annule le timer de thème avant de fermer
        if self.theme_timer_id:
            self.after_cancel(self.theme_timer_id)

        if self.timer.running:
            self.timer.pause()
        save_config(self.settings, self.stats)
        self.destroy()

def main() -> None:
    app = PomodoroApp()
    app.mainloop()

if __name__ == "__main__":
    main()
