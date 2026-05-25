from __future__ import annotations
from dataclasses import dataclass
import json

from ayu.utils import EventType


@dataclass
class Event:
    event_type: EventType
    event_payload: dict | list

    def serialize(self) -> str:
        return json.dumps(
            {"type": self.event_type, "payload": self.event_payload}, indent=4
        )

