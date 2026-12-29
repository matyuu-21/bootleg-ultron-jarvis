from core.assistant import Assistant

assistant = Assistant()
response = assistant.process_message("Hello Ultron.")

print("Response:", response)

messages = assistant.conversation.get_messages()

print("Conversation history:", messages)

assert len(messages) == 2
assert messages[0]["role"] == "user"
assert messages[1]["role"] == "assistant"

print("Conversation test passed!")