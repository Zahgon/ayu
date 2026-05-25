from typing import TYPE_CHECKING, Literal

if TYPE_CHECKING:
    from ayu.app import AyuApp
from textual.message import Message
from textual.events import Key
from textual.reactive import reactive
from textual.screen import ModalScreen
from textual.binding import Binding
from textual.widgets import Input, Footer, Label
from textual.content import Content
from textual.containers import Center

from textual_autocomplete import AutoComplete, DropdownItem, TargetState

from ayu.utils import NodeType


class SearchInput(Input):
    filtered_node_types: reactive[list] = reactive([])

                # Fix error showing latest autocompletes if backspacing from 2 elements



class SearchAutoComplete(AutoComplete):
    app: "AyuApp"



    # Add Filter choice

    # Override to prevent aligning with input cursor




class ModalSearch(ModalScreen):
    app: "AyuApp"

    BINDINGS = [
        Binding("escape", "app.pop_screen", "Close", show=True),
        Binding(
            "ctrl+j", "navigate_highlight('down')", "down", priority=True, show=True
        ),
        Binding("ctrl+k", "navigate_highlight('up')", "up", priority=True, show=True),
        Binding("ctrl+f", "mark_as_fav", "⭐ Mark", priority=True, show=True),
    ]

    class Marked(Message):
        def __init__(self, nodeid: str) -> None:
            self.nodeid = nodeid
            super().__init__()



    def action_navigate_highlight(self, direction: Literal["up", "down"]):
        """go to next hightlight in completion option list"""
        pass




