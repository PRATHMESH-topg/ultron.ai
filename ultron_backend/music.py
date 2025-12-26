import os
import random
import pygame

# ---- Initialize pygame mixer only once ----
pygame.mixer.init()

# ---- Base music folder ----
BASE_MUSIC_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "music")

# ---- Mood → Folder mapping ----
MUSIC_FOLDERS = {
    "favorite": os.path.join(BASE_MUSIC_DIR, "favorite"),
    "sad": os.path.join(BASE_MUSIC_DIR, "sad"),
    "happy": os.path.join(BASE_MUSIC_DIR, "happy"),
    "angry": os.path.join(BASE_MUSIC_DIR, "angry"),
}

# ---- Playlist Memory ----
current_playlist = []
current_index = -1
current_mood = None


def load_playlist(mood):
    """Load songs from the mood folder."""
    global current_playlist, current_mood

    if mood not in MUSIC_FOLDERS:
        return None, f"Sorry, sir. I don’t have songs for {mood}."

    folder = MUSIC_FOLDERS[mood]

    if not os.path.exists(folder):
        return None, f"Folder for {mood} songs is missing."

    songs = [
        os.path.join(folder, s)
        for s in os.listdir(folder)
        if s.endswith((".mp3", ".wav", ".ogg"))
    ]

    if not songs:
        return None, f"No songs found in {mood} playlist."

    current_playlist = songs
    current_mood = mood
    return songs, None



def play_random_song(mood: str):
    """Play a random song from mood playlist."""
    global current_playlist, current_index

    try:
        songs, error = load_playlist(mood)
        if error:
            return error

        # random song
        song = random.choice(songs)
        current_index = songs.index(song)

        pygame.mixer.music.stop()
        pygame.mixer.music.load(song)
        pygame.mixer.music.play()

        return f"Playing your {mood} song: {os.path.basename(song)}"

    except Exception as e:
        return f"Error playing music: {e}"


def pause_song():
    pygame.mixer.music.pause()
    return "Music paused."


def resume_song():
    pygame.mixer.music.unpause()
    return "Music resumed."


def stop_song():
    pygame.mixer.music.stop()
    return "Music stopped."


def next_song():
    """Play next song in the playlist."""
    global current_index, current_playlist

    if not current_playlist:
        return "No playlist loaded."

    current_index = (current_index + 1) % len(current_playlist)
    next_track = current_playlist[current_index]

    pygame.mixer.music.load(next_track)
    pygame.mixer.music.play()

    return f"Next song: {os.path.basename(next_track)}"


def previous_song():
    """Play previous song."""
    global current_index, current_playlist

    if not current_playlist:
        return "No playlist loaded."

    current_index = (current_index - 1) % len(current_playlist)
    prev_track = current_playlist[current_index]

    pygame.mixer.music.load(prev_track)
    pygame.mixer.music.play()

    return f"Previous song: {os.path.basename(prev_track)}"
