"""
Deckly - Stream Deck Style Launcher
A configurable button grid that executes commands on click.
"""

import json
import logging
import os
import subprocess
import sys
from pathlib import Path

from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon, QPixmap, QPainter, QFont, QColor
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QGridLayout,
    QPushButton,
    QMessageBox,
    QVBoxLayout,
    QLabel,
)


# Application directory (where main.py lives)
APP_DIR = Path(__file__).parent.resolve()
CONFIG_FILE = APP_DIR / "config.json"
LOG_FILE = APP_DIR / "deckly.log"
PLACEHOLDER_ICON = APP_DIR / "icons" / "placeholder.png"


def setup_logging():
    """Configure logging to both stdout and file."""
    logger = logging.getLogger("deckly")
    logger.setLevel(logging.INFO)
    
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # File handler
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    
    return logger


logger = setup_logging()


def calculate_button_size() -> int:
    """Calculate button size based on primary monitor resolution."""
    app = QApplication.instance()
    if app is None:
        return 80  # Default fallback
    
    screen = app.primaryScreen()
    if screen is None:
        return 80
    
    screen_height = screen.size().height()
    
    # Formula: base_size * (screen_height / 1080) with min 60, max 120
    base_size = 80
    calculated = int(base_size * (screen_height / 1080))
    button_size = max(60, min(120, calculated))
    
    logger.info(f"Screen height: {screen_height}px, Button size: {button_size}px")
    return button_size


def create_placeholder_icon(size: int) -> QPixmap:
    """Create a question mark placeholder icon programmatically."""
    pixmap = QPixmap(size, size)
    pixmap.fill(QColor(60, 60, 60))
    
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    
    # Draw question mark
    font = QFont("Arial", int(size * 0.5), QFont.Weight.Bold)
    painter.setFont(font)
    painter.setPen(QColor(150, 150, 150))
    painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "?")
    
    painter.end()
    return pixmap


def load_config() -> dict | None:
    """Load and validate config.json."""
    if not CONFIG_FILE.exists():
        return None
    
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            config = json.load(f)
        
        # Basic validation
        if "grid" not in config or "buttons" not in config:
            return None
        if "rows" not in config["grid"] or "columns" not in config["grid"]:
            return None
        
        return config
    except (json.JSONDecodeError, IOError) as e:
        logger.error(f"Error loading config: {e}")
        return None


def show_config_error():
    """Show error dialog for missing/invalid config."""
    msg = QMessageBox()
    msg.setIcon(QMessageBox.Icon.Critical)
    msg.setWindowTitle("Configuration Error")
    msg.setText("Missing or invalid configuration file.")
    msg.setInformativeText(f"Expected config file at:\n{CONFIG_FILE}")
    msg.setStandardButtons(QMessageBox.StandardButton.Ok)
    msg.exec()


class DeckButton(QPushButton):
    """A Stream Deck style button with icon and label."""
    
    def __init__(
        self,
        row: int,
        column: int,
        label: str = "",
        icon_path: str | None = None,
        cmd: str | None = None,
        params: list[str] | None = None,
        button_size: int = 80,
        parent=None
    ):
        super().__init__(parent)
        
        self.row = row
        self.column = column
        self.label_text = label
        self.cmd = cmd
        self.params = params or []
        self.button_size = button_size
        self.is_empty = cmd is None
        
        self._setup_ui(icon_path)
        self.clicked.connect(self._on_click)
    
    def _setup_ui(self, icon_path: str | None):
        """Configure button appearance."""
        self.setFixedSize(self.button_size, self.button_size)
        
        # Calculate icon size (leave room for label)
        icon_size = int(self.button_size * 0.55)
        
        # Load icon
        pixmap = None
        if icon_path:
            full_path = APP_DIR / icon_path
            if full_path.exists():
                pixmap = QPixmap(str(full_path))
            else:
                logger.warning(f"Icon not found: {full_path}")
        
        if pixmap is None or pixmap.isNull():
            pixmap = create_placeholder_icon(icon_size)
        else:
            pixmap = pixmap.scaled(
                icon_size, icon_size,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
        
        self.setIcon(QIcon(pixmap))
        self.setIconSize(QSize(icon_size, icon_size))
        
        # Style the button
        label_size = max(8, int(self.button_size * 0.12))
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: #2d2d2d;
                border: 1px solid #404040;
                border-radius: 8px;
                color: #ffffff;
                font-size: {label_size}px;
                padding-top: {int(self.button_size * 0.05)}px;
                text-align: bottom;
            }}
            QPushButton:hover {{
                background-color: #3d3d3d;
                border: 1px solid #505050;
            }}
            QPushButton:pressed {{
                background-color: #1d1d1d;
            }}
        """)
        
        # Set label text below icon
        if self.label_text:
            self.setText(self.label_text)
    
    def _on_click(self):
        """Handle button click."""
        if self.is_empty:
            logger.info(f"Empty slot clicked: button-{self.row}-{self.column}")
            return
        
        logger.info(f"Button clicked: {self.label_text} ({self.row}, {self.column})")
        
        if self.cmd:
            self._execute_command()
    
    def _execute_command(self):
        """Execute the configured command (fire and forget)."""
        try:
            full_command = [self.cmd] + self.params
            logger.info(f"Executing: {' '.join(full_command)}")
            
            # Fire and forget - don't wait for process
            subprocess.Popen(
                full_command,
                cwd=APP_DIR,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
            )
        except Exception as e:
            logger.error(f"Failed to execute command: {e}")


class DecklyWindow(QMainWindow):
    """Main application window."""
    
    def __init__(self, config: dict):
        super().__init__()
        
        self.config = config
        self.button_size = calculate_button_size()
        
        self._setup_ui()
    
    def _setup_ui(self):
        """Set up the main window UI."""
        self.setWindowTitle("Deckly")
        
        # Disable resizing
        self.setFixedSize(self.sizeHint())
        
        # Central widget with grid layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QGridLayout(central_widget)
        layout.setSpacing(4)
        layout.setContentsMargins(8, 8, 8, 8)
        
        rows = self.config["grid"]["rows"]
        columns = self.config["grid"]["columns"]
        
        # Create a map of button positions for quick lookup
        button_map = {}
        for btn_config in self.config["buttons"]:
            key = (btn_config["row"], btn_config["column"])
            button_map[key] = btn_config
        
        # Create buttons for each grid position
        for row in range(rows):
            for col in range(columns):
                btn_config = button_map.get((row, col))
                
                if btn_config:
                    button = DeckButton(
                        row=row,
                        column=col,
                        label=btn_config.get("label", ""),
                        icon_path=btn_config.get("icon"),
                        cmd=btn_config.get("cmd"),
                        params=btn_config.get("params", []),
                        button_size=self.button_size
                    )
                else:
                    # Empty slot
                    button = DeckButton(
                        row=row,
                        column=col,
                        button_size=self.button_size
                    )
                
                layout.addWidget(button, row, col)
        
        # Calculate and set fixed window size
        total_width = (self.button_size * columns) + (4 * (columns - 1)) + 16
        total_height = (self.button_size * rows) + (4 * (rows - 1)) + 16
        self.setFixedSize(total_width, total_height)
        
        # Dark theme for window
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1a1a1a;
            }
        """)
        
        logger.info(f"Window created: {total_width}x{total_height}px, Grid: {rows}x{columns}")


def main():
    """Application entry point."""
    app = QApplication(sys.argv)
    
    # Set application icon
    app_icon_path = APP_DIR / "icons" / "deckly.png"
    if app_icon_path.exists():
        app.setWindowIcon(QIcon(str(app_icon_path)))
    
    # Load configuration
    config = load_config()
    
    if config is None:
        show_config_error()
        sys.exit(1)
    
    logger.info("Configuration loaded successfully")
    
    # Create and show main window
    window = DecklyWindow(config)
    window.show()
    
    logger.info("Deckly started")
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
