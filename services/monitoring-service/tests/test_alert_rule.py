from decimal import Decimal
from uuid import UUID

import pytest
from src.domain.models.alert_rule import AlertRule
from src.domain.exceptions import InvalidThresholdError

class TestAlertRule:
    def test_alert_rule_creation_with_valid_threshold(self):
        alert_rule = AlertRule(
            organization_id=UUID("123e4567-e89b-12d3-a456-426614174000"),
            name="High CPU Usage",
            threshold=Decimal("10.00")
        )
        assert alert_rule.threshold == Decimal("10.00")
        assert alert_rule.is_active is True

    def test_alert_rule_creation_with_invalid_threshold(self):
        with pytest.raises(InvalidThresholdError):
            AlertRule(
                organization_id=UUID("123e4567-e89b-12d3-a456-426614174000"),
                name="High CPU Usage",
                threshold=Decimal("-5.00")
            )
            assert False, "Expected InvalidThresholdError to be raised for negative threshold"