from typing import List

from fastapi_pagination import Params, paginate
from quantum_notify_auth.constants import (
    EMAIL_DISPATCH_FEEDBACK,
    KAFKA_RECOVERY_QUEUE,
    EmailDispatchStatusEnum,
    EmailFeedbackStatusEnum,
)
from quantum_notify_auth.exceptions import AppException, error_log
from quantum_notify_auth.utils import (
    EmailFeedbackValidator,
    EmailRecipientFeedbackValidator,
    remove_none_fields,
)

from app.models import DeliveryReportModel
from app.producer import KafkaPublisher
from app.repositories import (
    CallbackHistoryRepository,
    DeliveryReportRepository,
    EmailReportRepository,
)


class DeliveryReportController:
    def __init__(
        self,
        delivery_report_repository: DeliveryReportRepository,
        email_report_repository: EmailReportRepository,
        callback_history_repository: CallbackHistoryRepository,
    ):
        self.delivery_report_repository = delivery_report_repository
        self.email_report_repository = email_report_repository
        self.callback_history_repository = callback_history_repository

    def get_all_report(self, page_params: Params, query_params: dict) -> paginate:
        return self.delivery_report_repository.advance_query(
            keyword=query_params.get("keyword"),
            date_filter={
                "date": query_params.get("date"),
                "min_date": query_params.get("min_date"),
                "max_date": query_params.get("max_date"),
                "column": query_params.get("date_column"),
            },
            sort_param={
                "order": query_params.get("sort_order"),
                "column": query_params.get("sort_by"),
            },
            paginate_data=True,
            page_params=page_params,
        )

    def get_email_report(
        self, email_id: str, page_params: Params, query_params: dict
    ) -> paginate:
        return self.email_report_repository.advance_query(
            keyword=query_params.get("keyword"),
            date_filter={
                "date": query_params.get("date"),
                "min_date": query_params.get("min_date"),
                "max_date": query_params.get("max_date"),
                "column": query_params.get("date_column"),
            },
            sort_param={
                "order": query_params.get("sort_order"),
                "column": query_params.get("sort_by"),
            },
            filter_params=remove_none_fields({"email_id": email_id}),
            paginate_data=True,
            page_params=page_params,
        )

    def get_recipient_report(
        self,
        email_id: str,
        recipient: str,
        page_params: Params,
        query_params: dict,
    ) -> paginate:
        return self.delivery_report_repository.advance_query(
            keyword=query_params.get("keyword"),
            date_filter={
                "date": query_params.get("date"),
                "min_date": query_params.get("min_date"),
                "max_date": query_params.get("max_date"),
                "column": query_params.get("date_column"),
            },
            sort_param={
                "order": query_params.get("sort_order"),
                "column": query_params.get("sort_by"),
            },
            filter_params=remove_none_fields(
                {
                    "email_id": email_id,
                    "recipient": recipient,
                }
            ),
            paginate_data=True,
            page_params=page_params,
        )

    def recipient_report(self, obj_data: dict):
        responses = obj_data.get("responses")
        user_id = obj_data.get("user_id")
        email_id = obj_data.get("email_id")
        batch_id = obj_data.get("batch_id")
        webhook_url = obj_data.get("webhook_url")
        feedback = []
        for response in responses:
            self.delivery_report_repository.create(
                obj_in={
                    "user_id": user_id,
                    "email_id": email_id,
                    "batch_id": batch_id,
                    "recipient": response.get("recipient"),
                    "route": obj_data.get("route"),
                    "submit_date": response.get("submit_date"),
                    "status": response.get("status"),
                    "is_final_status": response.get("final_status"),
                    "error": response.get("error"),
                    "comment": response.get("comment"),
                    "created_by": user_id,
                    "updated_by": user_id,
                }
            )
            feedback.append(
                EmailRecipientFeedbackValidator(
                    email=response.get("recipient"),
                    status=self.response_status(response.get("status")),
                )
            )
        self.email_report(
            user_id=user_id,
            email_id=email_id,
            batch_id=batch_id,
            total_recipients=len(responses),
            webhook_url=obj_data.get("webhook_url"),
        )
        self.publish_feedback(
            user_id=user_id,
            email_id=email_id,
            webhook_url=webhook_url,
            feedback=feedback,
        )

    # noinspection PyMethodMayBeStatic
    def response_status(self, status):
        if status == EmailDispatchStatusEnum.successful.value:
            return EmailFeedbackStatusEnum.sent.value
        return EmailFeedbackStatusEnum.server_error.value

    def email_report(
        self,
        user_id: str,
        email_id: str,
        batch_id: str,
        webhook_url: str,
        total_recipients: int,
    ):
        successful = DeliveryReportModel.email_report_successful(email_id=email_id)
        total_count = DeliveryReportModel.email_report(email_id=email_id)
        try:
            self.email_report_repository.update(
                filter_params={"email_id": email_id},
                obj_in={
                    "success_count": successful,
                    "failure_count": total_count - successful,
                },
            )
        except AppException.NotFoundException:
            self.email_report_repository.create(
                obj_in={
                    "user_id": user_id,
                    "email_id": email_id,
                    "batch_id": batch_id,
                    "webhook_url": webhook_url,
                    "success_count": successful,
                    "failure_count": total_recipients - successful,
                    "created_by": user_id,
                    "updated_by": user_id,
                }
            )
        return None

    def email_callback(self, obj_data: dict):
        return self.callback_history_repository.create(
            obj_in={
                "email_id": obj_data.get("email_id"),
                "url": obj_data.get("url"),
                "status_code": obj_data.get("status"),
                "is_successful": obj_data.get("success"),
                "retry_count": obj_data.get("retry"),
                "error": obj_data.get("error"),
                "comment": obj_data.get("comment"),
                "created_by": obj_data.get("user_id"),
                "updated_by": obj_data.get("user_id"),
            }
        )

    def email_callback_history(self, email_id: str, page_params: Params):
        return self.callback_history_repository.find_all(
            filter_param={"email_id": email_id},
            paginate_data=True,
            page_params=page_params,
        )

    # noinspection PyMethodMayBeStatic
    def publish_feedback(
        self,
        user_id: str,
        email_id: str,
        feedback: List[EmailRecipientFeedbackValidator],
        webhook_url: str,
    ):
        from app.tasks import send_to_recovery_queue

        if webhook_url:
            message = {
                "data": EmailFeedbackValidator(
                    user_id=user_id,
                    email_id=email_id,
                    webhook_url=webhook_url,
                    feedback=feedback,
                ),
                "metadata": {"topic": EMAIL_DISPATCH_FEEDBACK},
            }
            try:
                KafkaPublisher.publish_to_kafka(EMAIL_DISPATCH_FEEDBACK, message)
            except AppException.BadRequestException:
                send_to_recovery_queue(data=message, queue=KAFKA_RECOVERY_QUEUE)
                error_log(f"FeedbackPublishError{email_id, feedback}")
