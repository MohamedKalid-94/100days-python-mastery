# Day 55 - Music Playlist Organizer
# Concept: Review Project - a playlist manager combining classes (Day22-28),
# lists of objects, JSON persistence (Day18), and sorting - a step up from
# earlier list-only projects since songs are now proper objects, not just strings.

import json
import os

DATA_FILE = "playlist.json"


class Song:
    def __init__(self, title, artist, duration_seconds, genre="Unknown"):
        self.title = title
        self.artist = artist
        self.duration_seconds = duration_seconds
        self.genre = genre

    # --- A property-style helper - converts seconds into a readable M:SS format ---
    def get_duration_formatted(self):
        minutes = self.duration_seconds // 60
        seconds = self.duration_seconds % 60
        return f"{minutes}:{seconds:02d}"   # :02d pads seconds with a leading zero

    def to_dict(self):
        # --- Converting the object into a plain dict, so it CAN be saved as JSON ---
        # JSON doesn't know how to save custom objects directly - only
        # dicts, lists, strings, numbers, booleans, and None (from Day18).
        return {
            "title": self.title,
            "artist": self.artist,
            "duration_seconds": self.duration_seconds,
            "genre": self.genre,
        }

    # --- A class method (Day27-style) - an alternate constructor from a dict ---
    @classmethod
    def from_dict(cls, data):
        return cls(data["title"], data["artist"], data["duration_seconds"], data["genre"])

    def __str__(self):
        return f"{self.title} by {self.artist} ({self.get_duration_formatted()}) [{self.genre}]"


class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []   # a list of Song OBJECTS, not just strings

    def add_song(self, song):
        self.songs.append(song)
        print(f"Added: {song}")

    def remove_song(self, title):
        for song in self.songs:
            if song.title.lower() == title.lower():
                self.songs.remove(song)
                print(f"Removed: {title}")
                return
        print(f"Song '{title}' not found.")

    def get_total_duration(self):
        total_seconds = sum(song.duration_seconds for song in self.songs)
        minutes = total_seconds // 60
        seconds = total_seconds % 60
        return f"{minutes}:{seconds:02d}"

    def show_songs(self):
        if not self.songs:
            print("\nPlaylist is empty.")
            return

        print(f"\n--- {self.name} ({len(self.songs)} songs, {self.get_total_duration()} total) ---")
        for index, song in enumerate(self.songs, start=1):
            print(f"{index}. {song}")

    def sort_by_title(self):
        self.songs.sort(key=lambda song: song.title.lower())

    def sort_by_duration(self):
        self.songs.sort(key=lambda song: song.duration_seconds)

    def filter_by_genre(self, genre):
        return [song for song in self.songs if song.genre.lower() == genre.lower()]

    def save(self):
        data = {
            "name": self.name,
            "songs": [song.to_dict() for song in self.songs],   # list comprehension of dicts
        }
        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)
        print("Playlist saved.")

    @classmethod
    def load(cls):
        if not os.path.exists(DATA_FILE):
            return cls("My Playlist")   # no saved file yet - start fresh

        with open(DATA_FILE, "r") as file:
            data = json.load(file)

        playlist = cls(data["name"])
        # rebuilding Song OBJECTS from the plain dicts stored in JSON
        playlist.songs = [Song.from_dict(song_data) for song_data in data["songs"]]
        return playlist


# ============================================================
# Interactive menu
# ============================================================
def main():
    playlist = Playlist.load()

    while True:
        print(f"\n===== {playlist.name} =====")
        print("1. Show playlist")
        print("2. Add song")
        print("3. Remove song")
        print("4. Sort by title")
        print("5. Sort by duration")
        print("6. Filter by genre")
        print("7. Save playlist")
        print("8. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            playlist.show_songs()
        elif choice == "2":
            title = input("Title: ")
            artist = input("Artist: ")
            try:
                minutes = int(input("Duration - minutes: "))
                seconds = int(input("Duration - seconds: "))
            except ValueError:
                print("Invalid duration.")
                continue
            genre = input("Genre: ") or "Unknown"
            song = Song(title, artist, minutes * 60 + seconds, genre)
            playlist.add_song(song)
        elif choice == "3":
            title = input("Enter the title to remove: ")
            playlist.remove_song(title)
        elif choice == "4":
            playlist.sort_by_title()
            print("Sorted by title.")
        elif choice == "5":
            playlist.sort_by_duration()
            print("Sorted by duration.")
        elif choice == "6":
            genre = input("Enter genre to filter by: ")
            results = playlist.filter_by_genre(genre)
            if results:
                print(f"\n--- Songs in genre '{genre}' ---")
                for song in results:
                    print(song)
            else:
                print(f"No songs found in genre '{genre}'.")
        elif choice == "7":
            playlist.save()
        elif choice == "8":
            save_choice = input("Save before exiting? (y/n): ")
            if save_choice.lower() == "y":
                playlist.save()
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()