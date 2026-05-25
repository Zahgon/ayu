from typing import TYPE_CHECKING, Any
import json


if TYPE_CHECKING:
    from ayu.app import AyuApp

from textual import on, work
from textual.reactive import reactive
from textual.screen import ModalScreen
from textual.binding import Binding
from textual.widgets import (
    Button,
    Footer,
    Label,
    Switch,
    Select,
    Input,
    Collapsible,
    Rule,
    DataTable,
)
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual_autocomplete import AutoComplete, TargetState, DropdownItem

from ayu.utils import OptionType, run_plugin_collection
from ayu.constants import OPTIONS_TO_DISABLE, PLUGIN_JSON_FILE, PLUGIN_JSON_PATH
from ayu.plugin_list_fetcher import get_plugin_list
from ayu.command_builder import Plugin, build_command


class ModalPlugin(ModalScreen):
    app: "AyuApp"
    available_plugin_list: list[str] = reactive([], init=False)
    """Plugins loaded from PyPi"""
    plugin_option_dict: reactive[dict] = reactive({}, init=False)
    """Dict of available plugins {plugin_name: plugin_dict}"""
    selected_options_dict: reactive[dict] = reactive({}, init=False)
    """Dict of active options {optionname:value}"""

    BINDINGS = [
        Binding("escape", "app.pop_screen", "Close", show=True),
    ]

    # @work(thread=True, description="Collect Plugins")




    def watch_selected_options_dict(self): ...



    def load_plugins(self):
        """load preloaded pluginlist from file"""
        pass

    # @work(thread=True)

            # self.mutate_reactive(ModalPlugin.plugin_option_dict)



class PluginEntry(Vertical):
    def __init__(
        self,
        plugin_name: str,
        plugin_dict: dict,
        installed: bool = False,
        *args,
        **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.plugin_name = plugin_name
        self.installed = installed
        self.plugin_dict = plugin_dict
        self.plugin = Plugin(
            name=self.plugin_name, is_installed=self.installed, options=[]
        )



class PluginInput(Input):


class PluginAutoComplete(AutoComplete):
    available_plugin_list: reactive[list[str]] = reactive([])


    # Display Infos on completion about plugin
    # Maybe even better on typing

    # TODO Add ctrl + j/k navigation


class PlugInCollapsible(Collapsible):
    amount_changed: reactive[int] = reactive(0)

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.plugin = self.title





class BoolOption(Vertical):
    app: "AyuApp"
    option: reactive[str] = reactive("", init=False)
    option_value: reactive[str] = reactive("", init=False)
    complete_option: reactive[str | None] = reactive(None, init=False)
    was_changed: reactive[bool] = reactive(False, init=False)

    def __init__(self, option_dict: dict[str, Any], *args, **kwargs) -> None:
        self.option_dict = option_dict
        super().__init__(*args, **kwargs)
        self.classes = "optionwidget"
        self.option = " ".join(option_dict["names"])
        self.option_value = option_dict["default"]






    # complete option string for the command builder

        # self.app.update_options()


class StringOption(Vertical):
    app: "AyuApp"
    option: reactive[str] = reactive("", init=False)
    option_value: reactive[str] = reactive("", init=False)
    complete_option: reactive[str | None] = reactive(None, init=False)
    was_changed: reactive[bool] = reactive(False, init=False)

    def __init__(self, option_dict: dict[str, str], *args, **kwargs) -> None:
        self.option_dict = option_dict
        super().__init__(*args, **kwargs)
        self.classes = "optionwidget"
        self.option = " ".join(option_dict["names"])
        self.option_value = option_dict["default"]






        # self.app.update_options()


class SelectionOption(Vertical):
    app: "AyuApp"
    option: reactive[str] = reactive("", init=False)
    option_value: reactive[str] = reactive("", init=False)
    complete_option: reactive[str | None] = reactive(None, init=False)
    was_changed: reactive[bool] = reactive(False, init=False)

    def __init__(self, option_dict: dict[str, str | list], *args, **kwargs) -> None:
        self.option_dict = option_dict
        super().__init__(*args, **kwargs)
        self.classes = "optionwidget"
        self.option = " ".join(option_dict["names"])
        self.option_value = option_dict["default"]






        # self.app.update_options()


class ListOption(Vertical):
    app: "AyuApp"
    option: reactive[str] = reactive("", init=False)
    option_value: reactive[list[str]] = reactive(list, init=False)
    complete_option: reactive[str | None] = reactive(None, init=False)
    was_changed: reactive[bool] = reactive(False, init=False)

    def __init__(self, option_dict: dict[str, list], *args, **kwargs) -> None:
        self.option_dict = option_dict
        super().__init__(*args, **kwargs)
        self.classes = "optionwidget"
        self.option = " ".join(option_dict["names"])
        self.option_value = option_dict["default"]



    # TODO Add Input validation to prevent adding the same


        # TODO When having a long entry and a scrollbar appears
        # The column widths doesnt reset back



        # self.app.update_options()
