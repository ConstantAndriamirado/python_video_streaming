# cache/cache_manager.py

from config import CACHE_FILE

def is_cache_ready():
    """
    Vérifie si le fichier de cache existe et a une taille minimale.
    """
    try:
        import os
        size = os.path.getsize(CACHE_FILE)
        return size > 1024 * 100  # Au moins 100 Ko
    except FileNotFoundError:
        return False
