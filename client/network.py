# client/network.py

import requests
from config import VIDEO_URL, BUFFER_SIZE

def stream_video():
    """
    Lance une requête HTTP GET en mode stream pour lire la vidéo par petits morceaux.
    """
    print(f"🔗 Connexion à {VIDEO_URL}...")
    response = requests.get(VIDEO_URL, stream=True)
    
    if response.status_code == 200:
        print("✅ Connexion réussie, début du streaming...")
        for chunk in response.iter_content(chunk_size=BUFFER_SIZE):
            if chunk:
                yield chunk
    else:
        print(f"❌ Erreur : statut {response.status_code}")
        yield from ()
