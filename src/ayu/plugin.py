import os
import asyncio
import pytest
from pytest import Config, TestReport, Session, Parser
from _pytest.terminal import TerminalReporter, WarningReport

from ayu.event_dispatcher import send_event, check_connection
from ayu.classes.event import Event
from ayu.utils import (
    EventType,
    TestOutcome,
    get_pytest_current_options,
    remove_ansi_escapes,
    build_dict_tree,
    build_plugin_dict,
    get_coverage_data,
)

# import logging
# logging.basicConfig(level=logging.DEBUG)






class Ayu:
    def __init__(self, config: Config):
        self.config = config
        self.connected = False

        if check_connection():
            print("Websocket connected")
            self.connected = True
        else:
            self.connected = False
            print("Websocket not connected")
        self.load_current_options()
        self.load_used_plugin_infos()



    # must tryfirst, otherwise collection-only is returning

    # build test tree

    # gather status updates during run

    # summary after run for each tests
