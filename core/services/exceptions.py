"""Shared exceptions for the Phase 3 service layer."""


class ServiceError(Exception):
    """Base class for service-layer errors."""


class NotFoundError(ServiceError):
    """Raised when a referenced resource does not exist."""


class ConflictError(ServiceError):
    """Raised when an operation conflicts with existing state."""
