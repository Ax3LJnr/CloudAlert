from dataclasses import dataclass, field
from decimal import Decimal
from uuid import UUID, uuid4

from src.domain.exceptions import InvalidThresholdError

@dataclass
class AlertRule:
    organization_id: UUID
    name: str
    threshold: Decimal 
    id: UUID = field(default_factory=uuid4)
    is_active: bool = True

    def __post_init__(self) -> None:
        """Runs automatically after validate threshold and initializes the AlertRule instance."""
        self._validate_threshold(self.threshold)

    @staticmethod
    def _validate_threshold(value: Decimal) -> None:
        if value <= Decimal("0"):
            raise InvalidThresholdError(
                f"Threshold must be greater than zero, got {value}"
            )

    def update_threshold(self, new_threshold: Decimal) -> None:
        """Domain behavior: always validates before mutating state."""
        self._validate_threshold(new_threshold)
        self.threshold = new_threshold

    def deactivate(self) -> None:
        self.is_active = False