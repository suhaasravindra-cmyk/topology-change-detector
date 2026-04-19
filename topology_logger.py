import datetime
import json

class TopologyLogger:
    def __init__(self, filename="network_history.log"):
        self.filename = filename

    def log_event(self, event_type, details):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {event_type.upper()}: {details}\n"
        
        with open(self.filename, "a") as f:
            f.write(log_entry)
        
        # Also print to terminal as required by "Display changes"
        print(f"LOGGED: {log_entry.strip()}")