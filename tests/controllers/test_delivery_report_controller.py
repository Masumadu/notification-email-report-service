from unittest import mock

import pytest
from fastapi_pagination import Page, Params
from quantum_notify_auth.exceptions import AppException

from app.models import CallbackHistoryModel
from tests.base_test_case import BaseTestCase


class TestDeliveryReportController(BaseTestCase):
    @pytest.mark.controller
    def test_get_all_report(self, test_app):
        result = self.delivery_report_controller.get_all_report(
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

    @pytest.mark.controller
    def test_email_callback(self, test_app):
        result = self.delivery_report_controller.email_callback(
            obj_data=self.delivery_test_data.callback
        )

        assert result
        assert isinstance(result, CallbackHistoryModel)

    @pytest.mark.controller
    @mock.patch(
        "app.controllers.v1.delivery_report_controller.KafkaPublisher.publish_to_kafka"
    )
    def test_recipient_report_kafka_exc(self, mock_kafka, test_app):
        mock_kafka.side_effect = self.mock_kafka_exception
        result = self.delivery_report_controller.recipient_report(
            obj_data=self.delivery_test_data.recipient_report
        )
        assert not result

    @pytest.mark.controller
    @mock.patch("app.tasks.kafka_recovery_task.celery.send_task")
    @mock.patch(
        "app.controllers.v1.delivery_report_controller.KafkaPublisher.publish_to_kafka"
    )
    def test_recipient_report_celery_exc(self, mock_kafka, celery_mock, test_app):
        with pytest.raises(AppException.InternalServerException) as server_error:
            mock_kafka.side_effect = self.mock_kafka_exception
            celery_mock.side_effect = self.mock_amp_exception
            self.delivery_report_controller.recipient_report(
                obj_data=self.delivery_test_data.recipient_report
            )
        assert server_error.value.status_code == 500
