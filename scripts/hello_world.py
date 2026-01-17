"""
Hello World Script - Test script for Deckly launcher.
Creates a text file to verify button click execution.
"""

import sys
import os


def main():
    button_id = sys.argv[1] if len(sys.argv) > 1 else "unknown"
    
    # Write to app directory (where the script is launched from)
    filename = f"hello-world-button-{button_id}.txt"
    
    try:
        with open(filename, "w") as f:
            f.write(f"Hello from button {button_id}!\n")
        print(f"Created: {filename}")
        return 0
    except Exception as e:
        print(f"Error creating file: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
