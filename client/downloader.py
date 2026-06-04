# client/downloader.py

from client.network import stream_video
from config import CACHE_FILE

def download_to_cache():
    """
    Télécharge la vidéo morceau par morceau et écrit dans un fichier cache.
    """
    with open(CACHE_FILE, 'wb') as f:
        for chunk in stream_video():
            f.write(chunk)
            print(f"📥 Chunk de {len(chunk)} octets écrit dans le cache.")
