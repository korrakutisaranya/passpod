# session.py
import time

class Session:
    def __init__(self, session_duration=300):
        self.logged_in = False
        self.session_start = None
        self.session_duration = session_duration  # 5 minutes by default

    def start_session(self):
        """Starts the session."""
        self.logged_in = True
        self.session_start = time.time()
        print("Session started.")

    def end_session(self):
        """Ends the session."""
        self.logged_in = False
        self.session_start = None
        print("Session ended.")

    def is_session_active(self):
        """Checks if the session is still active based on duration."""
        if not self.logged_in:
            return False
        elapsed = time.time() - self.session_start
        if elapsed > self.session_duration:
            print("Session expired.")
            self.end_session()
            return False
        return True

    def update(self):
        """Refresh session timer on user action to keep the session alive."""
        if self.logged_in:
            self.session_start = time.time()
