import customtkinter as ctk
import vlc
import os
import time
import threading
import subprocess
from tkinter import PhotoImage
from PIL import Image, ImageTk
import requests
from bs4 import BeautifulSoup

# Configuration
SERVER_FOLDER = "server"
LOGO_PATH = "assets/logo.png"
SERVER_IP = "127.0.0.1"  # ✅ Adresse IP locale ou 127.0.0.1 si local

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


class VideoPlayer(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("🎬 Client de Streaming Vidéo")
        self.geometry("1280x720")
        self.configure(bg="#08103e")
        self.bind("<Configure>", self.resize_description)

        # VLC setup
        self.instance = vlc.Instance()
        self.player = self.instance.media_player_new()

        # ⬅️ Barre latérale gauche
        self.sidebar = ctk.CTkFrame(self, width=250, fg_color="#08103e", corner_radius=20)
        self.sidebar.pack(side="left", fill="y", padx=10, pady=10)

        # 🔄 Logo animé
        logo_image = Image.open(LOGO_PATH).resize((100, 100))
        self.logo_frames = [ImageTk.PhotoImage(logo_image.rotate(i * 10)) for i in range(36)]
        self.logo_index = 0
        self.logo = ctk.CTkLabel(self.sidebar, image=self.logo_frames[0], text="")
        self.logo.pack(pady=10)
        self.animate_logo()

        # 📄 Description
        self.description = ctk.CTkLabel(
            self.sidebar,
            text="📄 Liste des vidéos disponibles sur le serveur\n\nCliquez pour jouer.",
            font=ctk.CTkFont(size=14),
            text_color="white",
            justify="left",
            wraplength=220
        )
        self.description.pack(padx=10, pady=10)

        # 📂 Liste des vidéos
        self.video_listbox = ctk.CTkFrame(self.sidebar, fg_color="#08103e")
        self.video_listbox.pack(fill="both", expand=True, padx=10, pady=10)
        self.video_buttons = []
        self.load_video_list()

        # 🎥 Zone vidéo principale
        self.video_frame = ctk.CTkFrame(self, corner_radius=20)
        self.video_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        self.video_panel = ctk.CTkLabel(self.video_frame, text="")
        self.video_panel.pack(expand=True, fill="both")

        # 🎮 Contrôles
        controls = ctk.CTkFrame(self.video_frame)
        controls.pack(pady=10)

        self.play_btn = ctk.CTkButton(controls, text="▶️ Play", command=self.play_pause)
        self.play_btn.grid(row=0, column=0, padx=5)

        self.replay_btn = ctk.CTkButton(controls, text="🔁 Rejouer", command=self.replay)
        self.replay_btn.grid(row=0, column=1, padx=5)

        self.speed_slider = ctk.CTkSlider(controls, from_=0.1, to=4.0, number_of_steps=39, width=200, command=self.set_speed)
        self.speed_slider.set(1.0)
        self.speed_slider.grid(row=0, column=2, padx=10)

        self.speed_label = ctk.CTkLabel(controls, text="🔄 Vitesse: x1.0")
        self.speed_label.grid(row=0, column=3, padx=10)

        self.time_label = ctk.CTkLabel(controls, text="⏳ 0:00 / 0:00")
        self.time_label.grid(row=0, column=4, padx=10)

        self.after(500, self.set_video_output)
        self.update_time()

    def set_video_output(self):
        self.update_idletasks()
        hwnd = self.video_panel.winfo_id()
        if os.name == "nt":
            self.player.set_hwnd(hwnd)
        else:
            self.player.set_xwindow(hwnd)

    def play_pause(self):
        if self.player.is_playing():
            self.player.pause()
            self.play_btn.configure(text="▶️ Play")
        else:
            self.player.play()
            self.play_btn.configure(text="⏸ Pause")

    def replay(self):
        self.player.stop()
        self.player.play()
        self.speed_slider.set(1.0)
        self.speed_label.configure(text="🔄 Vitesse: x1.0")

    def set_speed(self, val):
        val = round(float(val), 1)
        self.player.set_rate(val)
        self.speed_label.configure(text=f"🔄 Vitesse: x{val}")

    def update_time(self):
        try:
            total = self.player.get_length() // 1000
            current = self.player.get_time() // 1000
            if total > 0:
                remaining = total - current
                self.time_label.configure(text=f"⏳ {self.format_time(current)} / {self.format_time(total)} (reste {self.format_time(remaining)})")
        except:
            pass
        self.after(1000, self.update_time)

    def animate_logo(self):
        self.logo.configure(image=self.logo_frames[self.logo_index])
        self.logo_index = (self.logo_index + 1) % len(self.logo_frames)
        delay = int(100 + 200 * abs((18 - self.logo_index) / 18))
        self.after(delay, self.animate_logo)

    def format_time(self, seconds):
        m, s = divmod(seconds, 60)
        return f"{int(m)}:{s:02}"

    def resize_description(self, event=None):
        if hasattr(self, "description"):
            self.description.configure(wraplength=self.sidebar.winfo_width() - 20)

    def load_video_list(self):
        for btn in self.video_buttons:
            btn.destroy()
        self.video_buttons.clear()

        # 🔗 Accès à la page HTML du serveur distant
        url = f"http://{SERVER_IP}:8000/"
        try:
            response = requests.get(url)
            soup = BeautifulSoup(response.text, "html.parser")

            for link in soup.find_all('a'):
                href = link.get('href')
                if href.endswith(".mp4"):
                    btn = ctk.CTkButton(
                        self.video_listbox,
                        text=href,
                        command=lambda f=href: self.load_and_play_video(f),
                        fg_color="#0d1b57",
                        hover_color="#133075",
                        corner_radius=10
                    )
                    btn.pack(fill="x", pady=5)
                    self.video_buttons.append(btn)
        except Exception as e:
            print(f"Erreur lors du chargement des vidéos depuis {url} : {e}")
            print("⛔ Tentative d'exécution de fix_videos.py ...")
            subprocess.run(["python", "fix_videos.py"])  # 🛠 Lancement automatique

    def load_and_play_video(self, filename):
        try:
            self.player.stop()
            url = f"http://{SERVER_IP}:8000/{filename}"
            media = self.instance.media_new(url)
            self.player.set_media(media)
            self.player.play()
            self.play_btn.configure(text="⏸ Pause")
            self.speed_slider.set(1.0)
            self.speed_label.configure(text="🔄 Vitesse: x1.0")
        except Exception as e:
            print(f"⛔ Erreur de lecture vidéo : {e}")
            print("🛠 Exécution de fix_videos.py pour réparer les vidéos ...")
            subprocess.run(["python", "fix_videos.py"])  # Lance automatiquement le script de réparation


if __name__ == "__main__":
    app = VideoPlayer()
    app.mainloop()
