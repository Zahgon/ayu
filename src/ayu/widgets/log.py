from textual.containers import Center
from textual.widgets import Log, Label


class LogViewer(Center):



class LogLabel(Label):
    "Label for log"


class OutputLog(Log):
    can_focus = False
    """Log to display command outputs"""
