"""M01 Core Kernel — plugin_manager.

Purpose
-------
Registers plugins and hook callbacks, enabling opt-in extension of core
behaviour without modifying kernel code.

Boundary
--------
* Extension registry only. No business logic.

Code → tests/core/test_plugin_manager.py · 🔒 locked (M01).
"""

from __future__ import annotations

from typing import Any, Callable, Dict, List, Optional


class PluginManager:
    def __init__(self) -> None:
        self._plugins: Dict[str, Any] = {}
        self._enabled: Dict[str, bool] = {}
        self._hooks: Dict[str, List[Callable[..., Any]]] = {}

    def register_plugin(self, name: str, plugin: Any, *, enabled: bool = True) -> None:
        if not name.strip():
            raise ValueError("PLG-0001: plugin name cannot be empty")
        self._plugins[name] = plugin
        self._enabled[name] = enabled

    def unregister(self, name: str) -> bool:
        if name in self._plugins:
            del self._plugins[name]
            self._enabled.pop(name, None)
            return True
        return False

    def get(self, name: str) -> Optional[Any]:
        return self._plugins.get(name)

    def enable(self, name: str) -> bool:
        if name in self._plugins:
            self._enabled[name] = True
            return True
        return False

    def disable(self, name: str) -> bool:
        if name in self._plugins:
            self._enabled[name] = False
            return True
        return False

    def is_enabled(self, name: str) -> bool:
        return bool(self._enabled.get(name, False))

    def list_plugins(self) -> Dict[str, bool]:
        return dict(self._enabled)

    def register_hook(self, hook_name: str, fn: Callable[..., Any]) -> None:
        if not callable(fn):
            raise ValueError("PLG-0002: hook must be callable")
        self._hooks.setdefault(hook_name, []).append(fn)

    def call_hook(self, hook_name: str, *args: Any, **kwargs: Any) -> List[Any]:
        results: List[Any] = []
        for fn in self._hooks.get(hook_name, []):
            try:
                results.append(fn(*args, **kwargs))
            except Exception as exc:  # noqa: BLE001 - isolate hook failures
                results.append(exc)
        return results

    def enabled_plugins(self) -> List[str]:
        return sorted(name for name, enabled in self._enabled.items() if enabled)

    def __len__(self) -> int:
        return len(self._plugins)
