class DomainError(Exception):
    """Base exception for all domain errors."""

class InvalidThresholdError(DomainError):
    """Raised when an alert rule threshold is not positive."""