from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ayu.app import AyuApp


from textual.reactive import reactive
from textual.widgets import Rule, Button
from textual.message import Message
from textual.containers import Vertical, Horizontal

from ayu.utils import TestOutcome


class ToggleRule(Rule):
    test_result: reactive[TestOutcome | None] = reactive(None)
    widget_is_displayed: reactive[bool] = reactive(True)

    class Toggled(Message):
        def __init__(self, togglerule: ToggleRule) -> None:
            self.togglerule: ToggleRule = togglerule
            super().__init__()


    def __init__(self, target_widget_id: str, *args, **kwargs) -> None:
        self.target_widget_id = target_widget_id
        super().__init__(*args, **kwargs)





class ButtonPanel(Vertical):
    app: "AyuApp"
    tests_running: reactive[bool] = reactive(False, init=False)
    file_watcher: reactive[bool] = reactive(False, init=False)




