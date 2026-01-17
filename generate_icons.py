"""
Generate placeholder icons for testing.
Run this script once to create the test icons.
"""

from pathlib import Path
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QPainter, QFont, QColor, QBrush
from PyQt6.QtWidgets import QApplication
import sys


def create_icon(text: str, filename: str, bg_color: str, text_color: str = "#ffffff"):
    """Create a simple icon with text/emoji."""
    size = 64
    pixmap = QPixmap(size, size)
    pixmap.fill(QColor(bg_color))
    
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    
    # Draw text/emoji
    font = QFont("Segoe UI Emoji", 32)
    painter.setFont(font)
    painter.setPen(QColor(text_color))
    painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, text)
    
    painter.end()
    
    # Save
    icons_dir = Path(__file__).parent / "icons"
    icons_dir.mkdir(exist_ok=True)
    pixmap.save(str(icons_dir / filename))
    print(f"Created: {icons_dir / filename}")


def create_placeholder():
    """Create the question mark placeholder icon."""
    size = 64
    pixmap = QPixmap(size, size)
    pixmap.fill(QColor("#3d3d3d"))
    
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    
    font = QFont("Arial", 36, QFont.Weight.Bold)
    painter.setFont(font)
    painter.setPen(QColor("#888888"))
    painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "?")
    
    painter.end()
    
    icons_dir = Path(__file__).parent / "icons"
    icons_dir.mkdir(exist_ok=True)
    pixmap.save(str(icons_dir / "placeholder.png"))
    print(f"Created: {icons_dir / 'placeholder.png'}")


def main():
    app = QApplication(sys.argv)
    
    # Create animal icons using emoji
    create_icon("🐱", "cat.png", "#4a4a4a")
    create_icon("🐕", "dog.png", "#4a4a4a")
    create_icon("🦆", "duck.png", "#4a4a4a")
    create_icon("🐄", "cow.png", "#4a4a4a")
    
    # Create placeholder
    create_placeholder()
    
    print("\nAll icons created successfully!")


if __name__ == "__main__":
    main()
