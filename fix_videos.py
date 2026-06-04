import os
import subprocess

# 📁 Dossier contenant les vidéos
video_folder = "server"

# 🔍 Types de fichiers à traiter
video_exts = [".mp4", ".mov", ".m4v"]

# 🔁 Parcourir les fichiers du dossier
for filename in os.listdir(video_folder):
    filepath = os.path.join(video_folder, filename)
    name, ext = os.path.splitext(filename)
    
    if ext.lower() in video_exts:
        fixed_filename = f"{name}_fixed{ext}"
        fixed_filepath = os.path.join(video_folder, fixed_filename)
        
        # 🛠️ Commande FFmpeg
        command = [
            "ffmpeg",
            "-y",  # overwrite
            "-i", filepath,
            "-movflags", "faststart",
            "-c", "copy",
            fixed_filepath
        ]
        
        print(f"🔄 Fixing: {filename}")
        subprocess.run(command)

        # ✅ Remplacer l'original si fixé avec succès
        if os.path.exists(fixed_filepath):
            os.remove(filepath)
            os.rename(fixed_filepath, filepath)
            print(f"✅ Fixed and replaced: {filename}")

print("\n🎉 Tous les fichiers ont été fixés avec succès.")