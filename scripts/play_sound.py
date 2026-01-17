"""
Play Sound Script - Test script for Deckly launcher.
Plays a WAV file passed as an argument using Windows winsound.
"""

import sys
import os


def main():
    if len(sys.argv) < 2:
        print("Usage: python play_sound.py <sound_file>")
        return 1
    
    sound_file = sys.argv[1]
    
    # Make path absolute if relative
    if not os.path.isabs(sound_file):
        # Resolve relative to script's parent directory (app root)
        app_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        sound_file = os.path.join(app_dir, sound_file)
    
    if not os.path.exists(sound_file):
        print(f"Error: Sound file not found: {sound_file}")
        return 1
    
    print(f"Playing: {sound_file}")
    
    try:
        import winsound
        winsound.PlaySound(sound_file, winsound.SND_FILENAME)
        print("Playback complete.")
        return 0
    except Exception as e:
        print(f"Error playing sound: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
