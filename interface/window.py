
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
    QFrame,
    QMessageBox
)

from PySide6.QtCore import Qt, QThread,  Signal
from core.assistant import Assistant

class ResponseWorker(QThread):
    response_ready = Signal(str)

    def __init__(self, assistant, message):
        super().__init__()

        self.assistant = assistant 
        self.message = message

    def run(self):
        try:
            response = self.assistant.process_message(self.message)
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

        self.resize(
            config.window_width,
            config.window_height
        )

        self.setMinimumSize(
            config.minimum_width,
            config.minimum_height
        )

        self.setup_ui()
        self.apply_theme()
        self.load_conversation_history()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(25, 20, 25, 20)
        main_layout.setSpacing(18)

        conversation_header = QHBoxLayout()

        chat_title = QLabel("CONVERSATION")
        chat_title.setObjectName("section_title")

        conversation_header.addWidget(chat_title)
        conversation_header.addStretch()

        self.status_label = QLabel(config.default_status)
        self.status_label.setObjectName("status")

        conversation_header.addWidget(self.status_label)

        self.clear_button = QPushButton("Clear History")
        self.clear_button.setObjectName("clear_button")
        self.clear_button.clicked.connect(
            self.clear_conversation
        )

        conversation_header.addWidget(self.clear_button)

        main_layout.addLayout(conversation_header)

        assistant_panel = QFrame()
        assistant_panel.setObjectName("assistant_panel")

        assistant_layout = QVBoxLayout(assistant_panel)
        assistant_layout.setContentsMargins(20, 25, 20, 25)

        assistant_name = QLabel("ULTRON")
        assistant_name.setObjectName("assistant_name")
        assistant_name.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        assistant_subtitle = QLabel("PERSONAL AI ASSISTANT")
        assistant_subtitle.setObjectName("subtitle")
        assistant_subtitle.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        assistant_layout.addStretch()
        assistant_layout.addWidget(assistant_name)
        assistant_layout.addWidget(assistant_subtitle)
        assistant_layout.addStretch()

        main_layout.addWidget(assistant_panel, 2)

        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)
        self.chat_display.setObjectName("chat_display")

        main_layout.addWidget(self.chat_display, 3)

        input_layout = QHBoxLayout()

        self.message_input = QLineEdit()
        self.message_input.setPlaceholderText(
            "Enter a command: "
        )

        self.message_input.returnPressed.connect(
            self.send_message   
        )

        self.send_button = QPushButton("SEND")
        self.send_button.clicked.connect(
            self.send_message   
        )

        input_layout.addWidget(self.message_input)
        input_layout.addWidget(self.send_button)

        main_layout.addLayout(input_layout)

    def send_message(self):
        message = self.message_input.text().strip()

        if not message:
            return

        if (
            self.response_worker
            and self.response_worker.isRunning()
        ):
            return

        self.chat_display.append(f"\nYOU: {message}")

        self.message_input.clear()
        self.message_input.setEnabled(False)
        self.send_button.setEnabled(False)
        self.clear_button.setEnabled(False)

        self.status_label.setText("Processing...")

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
        self.send_button.setEnabled(True)
        self.clear_button.setEnabled(True)

        self.message_input.setFocus()

        self.status_label.setText(config.default_status)

    def load_conversation_history(self):
        messages = self.assistant.conversation.get_messages()

        self.chat_display.clear()

        if not messages:
            self.chat_display.setPlainText(
                "ULTRON: Systems Initialized. \n"
                "ULTRON: Awaiting Instructions"
            )
            return

        self.chat_display.append(
            "ULTRON: Previous Conversation Restored"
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
        if (
            self.response_worker
            and self.response_worker.isRunning()
        ):
            return

        answer = QMessageBox.question(
            self,
            "Clear Conversation",
            "Are you sure?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        self.assistant.clear_conversation()

        self.chat_display.clear()
        self.chat_display.setPlainText(
            "ULTRON: Conversation History Cleared."
        )

    def closeEvent(self, event):
        if (
            self.response_worker
            and self.response_worker.isRunning()
        ):
            self.response_worker.wait()

        event.accept()

    def apply_theme(self):
        stylesheet = """
            QMainWindow {
                background-color: THEME_BACKGROUND;
            }

            QWidget {
                color: THEME_TEXT;
                font-family: Segoe UI;
                font-size: 13px;
            }

            QLabel#status {
                color: THEME_ACCENT;
                font-size: 11px;
                font-weight: bold;
            }

            QFrame#assistant_panel {
                background: qlineargradient(
                  x1: 0, y1: 0,
                  x2: 1, y2: 1,
                  stop: 0 THEME_PANEL;
                  stop: 0.5 THEME_SECONDARY,
                  stop: 1 THEME_BACKGROUND  
                );

                border: 1px solid THEME_ACCENT;
                border-radius: 14px;
            }

            QLabel#assistant_name {
                color: THEME_ACCENT_HOVER;
                font-size: 34px;
                font-weight: bold;
            }

            QLabel#subtitle {
                color: THEME_MUTED;
                font-size: 10px;
            }

            QLabel#section_title {
                color: THEME_ACCENT;
                font-size: 12px;
                font-weight: bold;
            }

            QTextEdit {
                background-color: THEME_PANEL;
                border: 1px solid THEME_SECONDARY;
                border-radius: 10px;
                padding: 12px;
                selection-background-color: THEME_ACCENT;
            }

            QLineEdit {
                background-color: THEME_SECONDARY;
                border: 1px solid THEME_SECONDARY;
                border-radius: 10px;
                padding: 12px;
                selection-background-color: THEME_ACCENT;
            }

            QLineEdit {
                background-color: THEME_SECONDARY;
                border: 1px solid THEME_MUTED;
                border-radius: 8px;
                padding: 12px;
                color: THEME_TEXT;
                selection-background-color: THEME_ACCENT;
            }

            QLineEdit {
                background-color: THEME_ACCENT;
                color: THEME_TEXT;
                border: none;
                border-radius: 8px;
                padding: 10px 18px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: THEME_ACCENT_HOVER;
            }

            QPushButton:disabled {
                background-color: THEME_SECONDARY;
                color: THEME_MUTED;
            }
        """

        theme_values = {
            "THEME_BACKGROUND": config.theme_background,
            "THEME_PANEL": config.theme_panel,
            "THEME_SECONDARY": config.theme_secondary,
            "THEME_ACCENT": config.theme_accent,
            "THEME_ACCENT_HOVER": config.theme_accent_hover,
            "THEME_TEXT": config.theme_text,
            "THEME_MUTED": config.theme_muted
        }

        for name, value in theme_values.items():
            stylesheet = stylesheet.replace(name, value)

        self.setStyleSheet(self.styleSheet)
