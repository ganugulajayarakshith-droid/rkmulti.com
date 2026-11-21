"""M01 Core Kernel — service_registry.

Purpose
-------
Named service registry with optional interface tagging, enabling modules
to look services up without coupling to concrete classes.

Boundary
--------
* Lookup + metadata only. No business logic.

Code → tests/core/test_service_registry.py · 🔒 locked (M01).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional


class ServiceRegistryError(RuntimeError):
    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


class ServiceRegistry:
    def __init__(self) -> None:
        self._services: Dict[str, Any] = {}
        self._interfaces: Dict[str, str] = {}
        self._metadata: Dict[str, dict] = {}

    def register(
        self,
        name: str,
        service: Any,
        *,
        interface: Optional[str] = None,
        metadata: Optional[dict] = None,
    ) -> None:
        if not name.strip():
            raise ServiceRegistryError("SRV-0001", "service name cannot be empty")
        self._services[name] = service
        if interface:
            self._interfaces[name] = interface
        self._metadata[name] = dict(metadata or {})

    def get(self, name: str) -> Optional[Any]:
        return self._services.get(name)

    def get_required(self, name: str) -> Any:
        service = self._services.get(name)
        if service is None:
            raise ServiceRegistryError("SRV-0002", f"unknown service {name!r}")
        return service

    def unregister(self, name: str) -> bool:
        existed = name in self._services
        self._services.pop(name, None)
        self._interfaces.pop(name, None)
        self._metadata.pop(name, None)
        return existed

    def has(self, name: str) -> bool:
        return name in self._services

    def list_services(self) -> Dict[str, Dict[str, Any]]:
        return {
            name: {
                "interface": self._interfaces.get(name),
                "metadata": self._metadata.get(name, {}),
            }
            for name in self._services
        }

    def services_by_interface(self, interface: str) -> List[str]:
        return sorted(
            name for name, iface in self._interfaces.items() if iface == interface
        )

    def __len__(self) -> int:
        return len(self._services)
