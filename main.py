import sys, config

from PySide6.QtWidgets import QApplication
from interface.window import UltronWindow

def main():
    app = QApplication(sys.argv)
    app.setApplicationName(config.app_name)
    
    window = UltronWindow()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()