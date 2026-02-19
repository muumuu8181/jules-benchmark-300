from dataclasses import dataclass, field
from typing import List, Dict, Any
import json

@dataclass
class Event:
    type: str
    data: Dict[str, Any]
    version: int

class EventStore:
    def __init__(self):
        self.events: List[Event] = []

    def append(self, event: Event):
        self.events.append(event)

    def replay(self, aggregate_id: str) -> Dict[str, Any]:
        state = {}
        for event in self.events:
            if event.data.get("aggregate_id") == aggregate_id:
                state = self._apply(state, event)
        return state

    def _apply(self, state: Dict, event: Event) -> Dict:
        if event.type == "Created":
            return {**event.data}
        elif event.type == "Updated":
            return {**state, **event.data}
        elif event.type == "Deleted":
            return {}
        return state
