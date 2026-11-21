"""M01 Core Kernel — dependency_container.

Purpose
-------
Lightweight dependency-injection container. Registers factories (or
instances) and resolves them, with singleton/transient lifetimes and
override support for tests.

Boundary
--------
* Wiring only. No business logic.

Code → tests/core/test_dependency_container.py · 🔒 locked (M01).
"""

from __future__ import annotations

from typing import Any, Callable, Dict, Optional


class DependencyError(RuntimeError):
    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


class DependencyContainer:
    def __init__(self) -> None:
        self._factories: Dict[str, Callable[[], Any]] = {}
        self._singletons: Dict[str, Any] = {}
        self._singleton_flags: Dict[str, bool] = {}

    def register(
        self, name: str, factory: Callable[[], Any], *, singleton: bool = True
    ) -> None:
        if not name.strip():
            raise DependencyError("DI-0001", "dependency name cannot be empty")
        if not callable(factory):
            raise DependencyError("DI-0002", "factory must be callable")
        self._factories[name] = factory
        self._singleton_flags[name] = singleton
        self._singletons.pop(name, None)

    def register_instance(self, name: str, instance: Any) -> None:
        self.register(name, lambda: instance, singleton=True)
        self._singletons[name] = instance

    def resolve(self, name: str) -> Any:
        if name in self._singletons:
            return self._singletons[name]
        factory = self._factories.get(name)
        if factory is None:
            raise DependencyError("DI-0003", f"unknown dependency {name!r}")
        value = factory()
        if self._singleton_flags.get(name, False):
            self._singletons[name] = value
        return value

    def override(self, name: str, factory: Callable[[], Any], *, singleton: bool = True) -> None:
        self.register(name, factory, singleton=singleton)

    def has(self, name: str) -> bool:
        return name in self._factories or name in self._singletons

    def clear(self) -> None:
        self._factories.clear()
        self._singletons.clear()
        self._singleton_flags.clear()
