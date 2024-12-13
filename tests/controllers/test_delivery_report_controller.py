import pytest
from fastapi_pagination import Page, Params

from tests.base_test_case import BaseTestCase


class TestDeliveryReportController(BaseTestCase):
    @pytest.mark.controller
    def test_get_all_report(self, test_app):
        result = self.delivery_report_controller.get_all_report(
            auth_user=self.mock_decode_token(self.delivery_model.user_id),
            page_params=Params(),
            query_params={},
        )

        assert result
        assert isinstance(result, Page)
        assert isinstance(result.items, list)

    @pytest.mark.controller
    def test_get_email_report(self, test_app):
        result = self.delivery_report_controller.get_email_report(
            email_id=str(self.email_report_model.id),
            auth_user=self.mock_decode_token(self.delivery_model.user_id),
            page_params=Params(),
            query_params={},
        )

        assert result
        assert isinstance(result, Page)
        assert isinstance(result.items, list)

    @pytest.mark.controller
    def test_get_recipient_report(self, test_app):
        result = self.delivery_report_controller.get_recipient_report(
            email_id=str(self.email_report_model.id),
            recipient=self.delivery_model.recipient,
            auth_user=self.mock_decode_token(self.delivery_model.user_id),
            page_params=Params(),
            query_params={},
        )

        assert result
        assert isinstance(result, Page)
        assert isinstance(result.items, list)

    @pytest.mark.controller
    def test_recipient_report(self, test_app):
        result = self.delivery_report_controller.recipient_report(
            obj_data=self.delivery_test_data.recipient_report
        )

        assert result is None

    @pytest.mark.controller
    def test_email_callback_history(self, test_app):
        result = self.delivery_report_controller.email_callback_history(
            email_id=str(self.email_report_model.email_id), page_params=Params()
        )

        assert result
        assert isinstance(result, Page)
        assert isinstance(result.items, list)
