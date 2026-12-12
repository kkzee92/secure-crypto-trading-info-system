"""Audit logging for security and compliance."""
import json
from datetime import datetime
import os

class AuditLogger:
    def __init__(self, log_file="audit.log"):
        self.log_file = log_file
        # Ensure secure permissions in production
    
    def log_event(self, event_type, details):
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "event": event_type,
            "details": details,
            "user": os.getenv("USER", "system")
        }
        with open(self.log_file, "a") as f:
            f.write(json.dumps(entry) + "\n")
        # In production: also send to SIEM or encrypted storage
