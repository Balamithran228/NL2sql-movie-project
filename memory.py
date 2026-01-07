
msg = []

def add_to_memory(entry: str):
    """Add a new conversation entry to memory, keeping only the latest 3."""
    global msg
    msg.append(entry)
    if len(msg) > 3:
        msg.pop(0)

def get_conversation_history() -> str:
    """Return the last 3 memory entries joined into a single string."""
    return "\n\n".join(msg)
