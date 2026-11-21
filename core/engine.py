"""M01 Core Kernel — engine.

Purpose
-------
Application bootstrap and lifecycle. Owns the start/stop ordering of
named components and wires core services together at runtime.

Boundary
--------
* Lifecycle + component registry only. No business logic.
* Start is ordered ascending by ``order``; stop is descending (LIFO).

Code → tests/core/test_engine.py · 🔒 locked (M01).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional


class EngineError(RuntimeError):
    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


@dataclass
class Component:
    name: str
    start: Optional[Callable[[], None]] = None
    stop: Optional[Callable[[], None]] = None
    order: int = 0
    started: bool = False


class Engine:
    """A minimal application engine."""

    def __init__(self, name: str = "commerce_platform") -> None:
        self.name = name
        self._components: Dict[str, Component] = {}
        self._state = "new"  # new -> running -> stopped

    def register(
        self,
        name: str,
        start: Optional[Callable[[], None]] = None,
        stop: Optional[Callable[[], None]] = None,
        *,
        order: int = 0,
    ) -> "Engine":
        if not name.strip():
            raise EngineError("ENG-0001", "component name cannot be empty")
        if name in self._components:
            raise EngineError("ENG-0002", f"component {name!r} already registered")
        self._components[name] = Component(name, start, stop, order=order)
        return self

    def start(self) -> "Engine":
        if self._state == "running":
            return self
        for component in sorted(self._components.values(), key=lambda c: c.order):
            if component.start:
                component.start()
            component.started = True
        self._state = "running"
        return self

    def stop(self) -> "Engine":
        if self._state == "stopped":
            return self
        for component in sorted(self._components.values(), key=lambda c: -c.order):
            if component.started and component.stop:
                component.stop()
            component.started = False
        self._state = "stopped"
        return self

    def component(self, name: str) -> Optional[Component]:
        return self._components.get(name)

    def is_running(self) -> bool:
        return self._state == "running"

    @property
    def state(self) -> str:
        return self._state

    def component_names(self) -> List[str]:
        return list(self._components)
