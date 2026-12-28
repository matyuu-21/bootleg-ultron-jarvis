import config

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QTextEdit,
    QLineEdit,
    QPushButton,
    QFrame
    
)

from PySide6.QtCore import Qt

class UltronWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTile(config.app_name)
        self.resize(config.window_width, config.window_height)
        self.setMaximumSize(
            config.minium_width,
            config.minimum_height
        )
        
        self.setup_ui()
        self.apply_theme()
    
    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(25, 20, 25, 20)
        main_layout.setSpacing(18)
        
        header = QHBoxLayout()
        
        title = QLabel("ULTRON")
        title.setObjectName("title")
        
        self.status_label = QLabel("SYSTEM ONLINE")
        self.status_label.setObjectName("status")
        
        header.addWidget(title)
        header.addStretch()
        header.addWidget(self.status_label)
        
        main_layout.addLayout(header)
        
        assistant_panel = QFrame()
        assistant_panel.setObjectName("assistant_panel")
        
        assistant_layout = QVBoxLayout(assistant_panel)
        assistant_layout.setContentsMargins(20, 25, 20, 25)
        
        assistant_name = QLabel("ULTRON")
        assistant_name.setObjectName("assistant_name")
        assistant_name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        assistant_subtitle = QLabel("Personal AI Assistant")
        assistant_subtitle.setObjectName("subtitle")
        assistant_subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        assistant_layout.addStretch()
        assistant_layout.addWidget(assistant_name)
        assistant_layout.addWidget(assistant_subtitle)
        assistant_layout.addStretch()
        
        chat_title = QLabel("Conversation")
        chat_title.setObjectName("section_tile")
        
        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)
        self.chat_display.setObjectName("chat_display")
        
        self.chat_display.setPlainText(
            "ULTRON: INITIALIZING SYSTEMS. \n"
            "ULTRON: Awaiting Instructions"
        )
        
        main_layout.addWidget(chat_title)
        main_layout.addWidget(self.chat_display, 3)
        
        input_layout = QHBoxLayout()
        
        self.message_input = QLineEdit()
        self.message_input.setPlaceholderText(
            "Enter command: "
        )
        
        self.message_inptu.returnPressed.connect(
            self.send_message
        )
        
        send_button = QPushButton("SEND")
        send_button.clicked.connect(self.send_message)
        
        input_layout.addWidget(self.message_input)
        input_layout.addWidget(send_button)
        
        main_layout.addLayout(input_layout)
        
    def send_message(self):
        message = self.message_input.text().strip()
        
        if not message:
            return

        self.chat_display.append(f"\nYOU: {message}")
        
        self.message_input.clear()
    
    def apply_theme(self):
        self.setStyleSheet("""
            QMainWindow {
                background-color: #09090d;
            }
            
            QWidget {
                color: #e8e1e4;
                font-family: Segoe UI;
                font-size: 13px;
            }
            
            QLabel#title {
                color: #f04452;
                font-size: 27px;
                font-weight: bold;
                letter-spacing: 4px;
            }
        
            QLabel#status {
                color: #e04450;
                font-size: 11px;
                font-weight: bold;
            }
            
            QFrame#assistant_panel {
                background: qlineargradient(
                    x1: 0, y1: 0,
                    x2: 1, y2: 1,
                    stop: 0 #260d13
                    stop: 1 #0b0b10
                );
                
                border: 1px solid #451923;
                border-radius: 14px;
            }
            
            Qlabel#assistant_name {
                color: #ff4655;
                font-size: 34px;
                font-weight: bold;
                letter-spacing: 8px;
            }
            
            Qlabel#subtitle {
                color: #a99aa0;
                font-size: 10px;
                letter-spacing: 4px;
            }
            
            Qlabel#section_title {
                color: #f04452;
                font-size: 12px;
                font-weight: bold;
                letter-spacing: 2px;
            }
            
            QtextEdit {
                background-color: #100d12;
                border: 1px solid #321820;
                border-radius: 10px;
                padding: 12px;
                selection-background-color: #8e2635;
            }
            
            QLineEdit {
                background-color: #17116;
                border: 1px solid #45202a;
                border-radius: 8px;
                padding: 12px;
                color: #ffffff;
            }
            
            QLineEdit:focus {
                border: 1px silid #f04452;
            }
            
            QPushButton {
                background-color: #a92738;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 12px 22px;
                font-weight: bold;
            }
            
            QPushButton:hover {
                background-color: #d63859;
            }
            
            QPushButton:pressed {
                background-color: #751c2a;
            }
            
        """)