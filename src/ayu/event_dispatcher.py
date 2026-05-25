from typing import Callable
from collections import defaultdict

from websockets.asyncio.server import serve
from websockets.asyncio.client import connect
from websockets.exceptions import ConnectionClosedOK, WebSocketException
import asyncio

from ayu.constants import MAX_EVENT_SIZE, WEB_SOCKET_HOST, WEB_SOCKET_PORT
from ayu.classes.event import Event
from ayu.utils import EventType, get_ayu_websocket_host_port


class EventDispatcher:
    def __init__(self, host: str = WEB_SOCKET_HOST, port: int = WEB_SOCKET_PORT):
        self.host = host
        self.port = port
        self.running = False
        self.server = None
        self.event_handler: defaultdict[EventType | None, list] = defaultdict(list)

        self.data = ""

    # Handler



    # Start Websocket Server

    # Stop Websocket Server


    def get_data(self):
        return self.data


# send events
async def send_event(
    event: Event, host: str = WEB_SOCKET_HOST, port: int = WEB_SOCKET_PORT
):
    # host, port = get_ayu_websocket_host_port()
    uri = f"ws://{host}:{port}"

    async with connect(uri) as websocket:
        await websocket.send(message=event.serialize())


async def is_websocket_connected():
    host, port = get_ayu_websocket_host_port()
    uri = f"ws://{host}:{port}"
    try:
        async with connect(uri) as _websocket:
            return True
    except (WebSocketException, ConnectionRefusedError, OSError):
        return False


def check_connection():
    return asyncio.run(is_websocket_connected())
