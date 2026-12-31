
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

from PySide6.QtCore import Qt, QThread,  Signal
from PySide6.QtWidgets import QMessageBox
from core.assistant import Assistant

class ResponseWorker(QThread):
    response_ready = Signal(str)
    
    def __init__(self, assistant, message):
        super().__init__()
        
        self.assistant = assistant
        self.message = message
    
    def run(self):
        try:
            response = self.assistant.process_message(
                self.message
            )
            
            self.response_ready.emit(response)
        
        except Exception as error:
            self.response_ready.emit(
                f"An error has occured: {error}"
            )


class UltronWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.assistant = Assistant()
        self.response_worker = None

        self.setWindowTitle(config.app_name)
        self.resize(config.window_width, config.window_height)
        self.setMinimumSize(
            config.minimum_width,
            config.minimum_height
        )

        self.setup_ui()
        self.apply_theme()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(25, 20, 25, 20)
        main_layout.setSpacing(18)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        conversation_header = QHBoxLayout()
        
        chat_title = QLabel("CONVERSATION")
        conversation_header.addWidget(chat_title)
        
        conversation_header.addStretch()
        
        self.clear_button = QPushButton("CLEAR HISTORY")
        self.clear_button.setObjectName("clear_button")
        self.clear_button.clicked.connect(self.clear_conversation)
        
        conversation_header.addWidget(self.clear_button)
        
        main_layout.addLayout(conversation_header)

        # Assistant panel
        assistant_panel = QFrame()
        assistant_panel.setObjectName("assistant_panel")

        assistant_layout = QVBoxLayout(assistant_panel)
        assistant_layout.setContentsMargins(20, 25, 20, 25)

        assistant_name = QLabel("ULTRON")
        assistant_name.setObjectName("assistant_name")
        assistant_name.setAlignment(Qt.AlignmentFlag.AlignCenter)

        assistant_subtitle = QLabel("PERSONAL AI ASSISTANT")
        assistant_subtitle.setObjectName("subtitle")
        assistant_subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        assistant_layout.addStretch()
        assistant_layout.addWidget(assistant_name)
        assistant_layout.addWidget(assistant_subtitle)
        assistant_layout.addStretch()

        main_layout.addWidget(assistant_panel, 2)

        # Conversation
        chat_title = QLabel("CONVERSATION")
        chat_title.setObjectName("section_title")

        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)
        self.chat_display.setObjectName("chat_display")

        self.chat_display.setPlainText(
            "ULTRON: SYSTEMS INITIALIZED.\n"
            "ULTRON: Awaiting your instructions."
        )

        main_layout.addWidget(chat_title)
        main_layout.addWidget(self.chat_display, 3)

        # Message input
        input_layout = QHBoxLayout()

        self.message_input = QLineEdit()
        self.message_input.setPlaceholderText(
            "Enter a command..."
        )

        self.message_input.returnPressed.connect(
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

        if self.response_worker and self.response_worker.isRunning():
            return

        self.chat_display.append(f"\nYOU: {message}")

        self.message_input.clear()
        self.message_input.setEnabled(False)

        self.status_label.setText("PROCESSING...")

        self.response_worker = ResponseWorker(
            self.assistant,
            message
        )

        self.response_worker.response_ready.connect(
            self.display_response   
        )

        self.response_worker.start()

    def display_response(self, response):
        self.chat_display.append(f"\nULTRON: {response}")

        self.message_input.setEnabled(True)
        self.message_input.setFocus()

        self.status_label.setText("SYSTEM ONLINE")

    def closeEvent(self, event):
        if self.response_worker and self.response_worker.isRunning():
            self.response_worker.wait()

        event.accept()
    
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
                    stop: 0 #260d13,
                    stop: 0.5 #140d12,
                    stop: 1 #0b0b10
                );

                border: 1px solid #451923;
                border-radius: 14px;
            }

            QLabel#assistant_name {
                color: #ff4655;
                font-size: 34px;
                font-weight: bold;
            }

            QLabel#subtitle {
                color: #a99aa0;
                font-size: 10px;
            }

            QLabel#section_title {
                color: #f04452;
                font-size: 12px;
                font-weight: bold;
            }

            QTextEdit {
                background-color: #100d12;
                border: 1px solid #321820;
                border-radius: 10px;
                padding: 12px;
                selection-background-color: #8e2635;
            }

            QLineEdit {
                background-color: #171116;
                border: 1px solid #45202a;
                border-radius: 8px;
                padding: 12px;
                color: #ffffff;
            }

            QLineEdit:focus {
                border: 1px solid #f04452;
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
                background-color: #d63849;
            }

            QPushButton:pressed {
                background-color: #751c2a;
            }
        """)

    def load_conversation_history(self):
        messages = self.assistant.conversation.get_messages()
        
        self.chat_display.clear()
        
        if not messages:
            self.chat_display.setPlainText(
                "ULTRON: SYSTEM ONLINE. How may I assist you?"
            )
            return
        
        self.chat_display.append(
            "ULTRON: Previous Conversation Restored."
        )
        
        for message in messages:
            if message["role"] == "user":
                speaker = "YOU"
            else:
                speaker = "ULTRON"
            
            self.chat_display.append(
                f"{speaker}: {message['content']}"
            )
    
    def clear_conversation(self):
        if self.worker and self.worker.isRunning():
            return
        
        answer = QMessageBox.question(
            self,
            "Clear Conversation"
            "Are you sure you want to delete all conversation history?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if answer != QMessageBox.Yes:
            return
        
        self.assistant.clear_conversation()
        
        self.chat_display.clear()
        self.chat_display.setPlainText(
            "ULTRON: History Cleared"
        )
        