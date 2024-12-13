import uuid

import pinject
from fastapi import APIRouter, Depends, Request
from fastapi_pagination import Page, Params
from quantum_notify_auth import AuthorizeRequest

from app.controllers.v1 import DeliveryReportController
from app.repositories import (
    CallbackHistoryRepository,
    DeliveryReportRepository,
    EmailReportRepository,
)
from app.schema.v1 import (
    CallbackHistorySchema,
    DeliveryReportSchema,
    QuerySchema,
    SmsReportSchema,
)

delivery_report_router = APIRouter()
delivery_report_base_url = "/email/api/v1/report"

obj_graph = pinject.new_object_graph(
    modules=None,
    classes=[
        DeliveryReportController,
        DeliveryReportRepository,
        EmailReportRepository,
        CallbackHistoryRepository,
    ],
)
report_controller: DeliveryReportController = obj_graph.provide(DeliveryReportController)


@delivery_report_router.get(
    "",
    response_model=Page[DeliveryReportSchema],
    dependencies=[Depends(AuthorizeRequest())],
)
def get_all_report(
    request: Request,
    query_params: QuerySchema = Depends(),  # noqa
    pagination: Params = Depends(),  # noqa
):
    return report_controller.get_all_report(
        auth_user=request.state.auth_user,
        page_params=pagination,
        query_params=query_params.model_dump(),
    )


@delivery_report_router.get(
    "/{email_id}",
    response_model=Page[SmsReportSchema],
    dependencies=[Depends(AuthorizeRequest())],
)
def get_email_report(
    email_id: uuid.UUID,
    request: Request,
    query_params: QuerySchema = Depends(),  # noqa
    pagination: Params = Depends(),  # noqa
):
    return report_controller.get_email_report(
        email_id=str(email_id),
        auth_user=request.state.auth_user,
        page_params=pagination,
        query_params=query_params.model_dump(),
    )


@delivery_report_router.get(
    "/{email_id}/{mail_address}",
    response_model=Page[DeliveryReportSchema],
    dependencies=[Depends(AuthorizeRequest())],
)
def get_recipient_report(
    email_id: uuid.UUID,
    mail_address: str,
    request: Request,
    query_params: QuerySchema = Depends(),  # noqa
    pagination: Params = Depends(),  # noqa
):
    return report_controller.get_recipient_report(
        email_id=str(email_id),
        recipient=mail_address,
        auth_user=request.state.auth_user,
        page_params=pagination,
        query_params=query_params.model_dump(),
    )


@delivery_report_router.get(
    "/{email_id}/history/callback",
    response_model=Page[CallbackHistorySchema],
    dependencies=[Depends(AuthorizeRequest())],
)
def sms_callback_history(email_id: uuid.UUID, pagination: Params = Depends()):  # noqa
    return report_controller.email_callback_history(
        email_id=str(email_id), page_params=pagination
    )
