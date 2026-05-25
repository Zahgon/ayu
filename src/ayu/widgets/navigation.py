from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ayu.app import AyuApp
from textual import work
from textual.reactive import reactive
from rich.style import Style
from textual.binding import Binding
from textual.widgets import Tree
from textual.widgets.tree import TreeNode, TreeDataType

from rich.text import Text, TextType

from ayu.utils import (
    EventType,
    NodeType,
    TestOutcome,
    get_nice_tooltip,
)
from ayu.constants import OUTCOME_SYMBOLS

TOGGLE_STYLE = Style.from_meta({"toggle": True})


class TestTree(Tree):
    app: "AyuApp"
    BINDINGS = [
        Binding("j,down", "cursor_down"),
        Binding("k,up", "cursor_up"),
        Binding("f", "mark_test_as_fav", "⭐ Mark"),
    ]
    show_root = False
    auto_expand = True
    guide_depth = 2

    counter_queued: reactive[int] = reactive(0)
    counter_passed: reactive[int] = reactive(0)
    counter_failed: reactive[int] = reactive(0)
    counter_skipped: reactive[int] = reactive(0)
    counter_marked: reactive[int] = reactive(0)

    filtered_data_test_tree: reactive[dict] = reactive({}, init=False)
    filtered_counter_total_tests: reactive[int] = reactive(0, init=False)
    filter: reactive[dict] = reactive(
        {
            "show_favourites": True,
            "show_failed": True,
            "show_skipped": True,
            "show_passed": True,
        },
    )











    def filter_tests(self, tests): ...


        # TODO remove empty nodes after filtering
        # for node in self._tree_nodes.values():
        #     self.log(f'{node}')
        #     if node:
        #         if node.children:
        #             continue
        #         else:
        #             node.remove()





    def on_tree_node_selected(self, event: Tree.NodeSelected):
        # self.notify(f"{','.join(event.node.data['markers'])}")
        ...
        # Run Test





    def process_label(self, label: TextType) -> Text:
        """Subclassed to handle [/] sequences, e.g. in parametrized tests"""
        pass










