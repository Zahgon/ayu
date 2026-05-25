import os
from pathlib import Path
from textual import work, on
from textual.app import App
from textual.binding import Binding
from textual.css.query import NoMatches
from textual.reactive import reactive
from textual.events import Key
from textual.widgets import Log, Header, Footer, Collapsible, Tree, Button
from textual.containers import Horizontal, Vertical
from textual_tags import Tag
from watchfiles import awatch, PythonFilter

from ayu.event_dispatcher import EventDispatcher
from ayu.constants import WEB_SOCKET_HOST, WEB_SOCKET_PORT
from ayu.utils import (
    EventType,
    NodeType,
    run_all_tests,
    remove_ansi_escapes,
    run_plugin_collection,
    run_test_collection,
)
from ayu.widgets.navigation import TestTree
from ayu.widgets.detail_viewer import DetailView, TestResultDetails
from ayu.widgets.filter import TreeFilter, MarkersFilter
from ayu.widgets.helper_widgets import ToggleRule, ButtonPanel
from ayu.widgets.modals.search import ModalSearch
from ayu.widgets.modals.plugin_manager import ModalPlugin
from ayu.widgets.coverage_explorer import CoverageExplorer
from ayu.widgets.log import OutputLog, LogViewer
from ayu.command_builder import build_command


class AyuApp(App):
    CSS_PATH = Path("assets/ayu.tcss")
    TOOLTIP_DELAY = 0.5

    BINDINGS = [
        Binding("ctrl+l", "run_tests", "Run Tests", show=True, priority=True),
        Binding("ctrl+l", "run_marked_tests", "Run ⭐ Tests", show=True, priority=True),
        Binding("s", "show_details", "Details", show=True),
        Binding("c", "clear_test_results", "Clear Results", show=True, priority=True),
        Binding("ctrl+r", "refresh", "Refresh", show=True, priority=True),
        Binding("O", "open_search", "Search", show=True, priority=True),
        Binding("L", "open_log", "Log", show=True),
        Binding("C", "open_coverage", "Coverage", show=True),
        Binding("P", "open_plugin", "Plugin", show=False),
    ]

    data_test_tree: reactive[dict] = reactive({}, init=False)
    counter_total_tests: reactive[int] = reactive(0, init=False)
    plugin_option_dict: reactive[dict] = reactive({}, init=False)
    selected_options_dict: reactive[dict] = reactive({}, init=False)

    filter: reactive[dict] = reactive(
        {
            "show_favourites": True,
            "show_failed": True,
            "show_skipped": True,
            "show_passed": True,
            "excluded_markers": {},
        },
        init=False,
    )
    test_results_ready: reactive[bool] = reactive(False, init=False)
    tests_running: reactive[bool] = reactive(False, init=False)
    file_watcher: reactive[bool] = reactive(False, init=False)
    markers: reactive[list[str]] = reactive(list)
    DEV: bool = False
    """Show The Log Collapsibles"""

    def __init__(
        self,
        test_path: Path | None = None,
        host: str | None = None,
        port: int | None = None,
        *args,
        **kwargs,
    ):
        self.host = host or os.environ.get("AYU_HOST") or WEB_SOCKET_HOST
        self.port = port or int(os.environ.get("AYU_PORT", 0)) or WEB_SOCKET_PORT
        self.dispatcher = None
        self.test_path = test_path
        super().__init__(*args, **kwargs)



        # Watcher
        # self.run_tests_on_change()






    # Get initial Data















    # Actions















    # Watchers
    # def watch_data_test_tree(self):
    #     self.query_one("#log_collection", Log).write_line(f"{self.data_test_tree}")


# https://watchfiles.helpmanual.io
