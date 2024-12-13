import pytest

from app.models import DeliveryReportModel
from tests.base_test_case import BaseTestCase, get_db_session


class TestDeliveryReportModel(BaseTestCase):
    @pytest.mark.model
    def test_delivery_report_model(self, test_app):
        with get_db_session() as db_session:
            result = db_session.query(DeliveryReportModel).get(self.delivery_model.id)
        assert result
        assert hasattr(result, "id")
        assert hasattr(result, "user_id")
        assert hasattr(result, "email_id")
        assert hasattr(result, "batch_id")
        assert hasattr(result, "recipient")
        assert hasattr(result, "route")
        assert hasattr(result, "status")
        assert hasattr(result, "is_final_status")
        assert hasattr(result, "error")
        assert hasattr(result, "comment")
        assert hasattr(result, "created_at")
        assert hasattr(result, "created_by")
        assert hasattr(result, "updated_at")
        assert hasattr(result, "updated_by")
        assert hasattr(result, "is_deleted")
        assert hasattr(result, "deleted_at")
        assert hasattr(result, "deleted_by")
