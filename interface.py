import tkinter as tk
from tkinter import ttk
import vlc
import os

class VideoPlayerGUI(tk.Tk):
    def __init__(self, video_path, description):
        super().__init__()
        self.title("Lecteur vidéo avec interface graphique")
        self.geometry("900x500")

        # VLC player instance
        self.instance = vlc.Instance()
        self.player = self.instance.media_player_new()

        # Layout 2 colonnes
        self.columnconfigure(0, weight=1, minsize=180)  # 20%
        self.columnconfigure(1, weight=4)               # 80%
        self.rowconfigure(0, weight=1)

        # Colonne 1 : description
        frame_left = ttk.Frame(self, padding=10)
        frame_left.grid(row=0, column=0, sticky="nswe")
        ttk.Label(frame_left, text="Description vidéo :", font=("Arial", 12, "bold")).pack(anchor="nw")
        self.desc_text = tk.Text(frame_left, width=25, height=30, wrap="word")
        self.desc_text.pack(expand=True, fill="both")
        self.desc_text.insert("1.0", description)
        self.desc_text.config(state="disabled")

        # Colonne 2 : vidéo + contrôles
        frame_right = ttk.Frame(self, padding=10)
        frame_right.grid(row=0, column=1, sticky="nswe")
        frame_right.rowconfigure(0, weight=1)
        frame_right.columnconfigure(0, weight=1)

        # Zone vidéo (canvas ou frame vide)
        self.video_panel = ttk.Frame(frame_right)
        self.video_panel.grid(row=0, column=0, sticky="nswe")

        # Controls
        controls_frame = ttk.Frame(frame_right)
        controls_frame.grid(row=1, column=0, sticky="ew", pady=10)

        # Boutons play/pause/stop
        self.play_button = ttk.Button(controls_frame, text="▶ Play", command=self.play)
        self.play_button.pack(side="left")

        self.pause_button = ttk.Button(controls_frame, text="⏸ Pause", command=self.pause)
        self.pause_button.pack(side="left")

        self.stop_button = ttk.Button(controls_frame, text="⏹ Stop", command=self.stop)
        self.stop_button.pack(side="left")

        # Vitesse lecture (slider)
        self.speed_var = tk.DoubleVar(value=1.0)
        ttk.Label(controls_frame, text="Vitesse :").pack(side="left", padx=(20, 0))
        self.speed_slider = ttk.Scale(controls_frame, from_=0.1, to=4.0, value=1.0, orient="horizontal",
                                      variable=self.speed_var, command=self.change_speed)
        self.speed_slider.pack(side="left", fill="x", expand=True, padx=5)

        # Initialiser VLC video dans le panel
        self._init_vlc()

        # Charger média
        self.media = self.instance.media_new(video_path)
        self.player.set_media(self.media)

    def _init_vlc(self):
        self.update()
        window_id = self.video_panel.winfo_id()
        if os.name == "nt":  # Windows
            self.player.set_hwnd(window_id)
        else:
            self.player.set_xwindow(window_id)

    def play(self):
        self.player.play()

    def pause(self):
        self.player.pause()

    def stop(self):
        self.player.stop()

    def change_speed(self, event=None):
        speed = self.speed_var.get()
        self.player.set_rate(speed)


if __name__ == "__main__":
    video_file = "server/sample.mp4"
    description = "Vidéo de test\nChemin : server/sample.mp4\nDescription : Exemple de vidéo pour test avec interface graphique."

    app = VideoPlayerGUI(video_file, description)
    app.mainloop()
