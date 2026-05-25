from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ayu.app import AyuApp

from textual import on, work
from textual.binding import Binding
from textual.reactive import reactive
from textual.containers import Horizontal, Vertical
from textual.widgets import Label, DataTable, TextArea

from ayu.utils import EventType, build_bar


class CoverageExplorer(Vertical):
    app: "AyuApp"

    coverage_dict: reactive[dict] = reactive({})
    selected_file: reactive[str] = reactive("")
    selected_line: reactive[list] = reactive([])








class CoverageLabel(Label):
    "Label for Coverage Explorer"


class CoverageTable(DataTable):
    """General Table for Coverage Information"""

    BINDINGS = [
        Binding("j, down", "cursor_down", "down", key_display="j/↓"),
        Binding("k, up", "cursor_up", "up", key_display="k/↑"),
        Binding("l, right", "go_to_lines", "to lines"),
    ]

    coverage_dict: reactive[dict] = reactive({})
    COLUMNS = ["Name", "Statements", "Missing", "Covered", ""]


    # Go to first row, when navigating down on last row

    # Go to last row, when navigating up on first row


    @on(DataTable.RowSelected)
    def test(self, event: DataTable.RowSelected): ...



class MissingLinesTable(DataTable):
    """Table for Missing Lines"""

    BINDINGS = [
        Binding("j, down", "cursor_down", "down", key_display="j/↓"),
        Binding("k, up", "cursor_up", "up", key_display="k/↑"),
        Binding("h, left", "back_to_coverage", "to cov table"),
    ]
    coverage_dict: reactive[dict] = reactive({})
    selected_file: reactive[str] = reactive("")


    # Go to first row, when navigating down on last row

    # Go to last row, when navigating up on first row




class CoverageFilePreview(TextArea):
    """Preview of Lines in source file"""

    selected_file: reactive[str] = reactive("")
    selected_line: reactive[int] = reactive(0)



