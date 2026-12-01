from colors import cyan


class ExternalService:
    """Simulates a third-party notification gateway with its own interface."""

    def dispatch(self, to, subject, body):
        print(cyan(f"[External Gateway] to={to} subject='{subject}' body='{body}'"))


class NotifierAdapter:
    """Adapts ExternalService to the send(user, message) interface the app expects."""

    def __init__(self, service):
        self.service = service

    def send(self, user, message):
        self.service.dispatch(user.email, "Library Notification", message)
