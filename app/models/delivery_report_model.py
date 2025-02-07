import uuid

import sqlalchemy as sa
from quantum_notify_auth.constants import EmailDispatchStatusEnum
from sqlalchemy.dialects.postgresql import JSONB

from app.core.database import Base, get_db_session

from .base_model import BaseModel


class DeliveryReportModel(Base, BaseModel):
    __tablename__ = "email_delivery_reports"
    id = sa.Column(sa.UUID, primary_key=True, default=uuid.uuid4)
    user_id = sa.Column(sa.String, nullable=False)
    email_id = sa.Column(sa.String, nullable=False)
    batch_id = sa.Column(sa.String, nullable=True)
    recipient = sa.Column(sa.String, nullable=False, index=True)
    route = sa.Column(sa.String, nullable=False, index=True)
    submit_date = sa.Column(
        sa.DateTime(timezone=True), nullable=False, server_default="now()"
    )
    status = sa.Column(sa.String, nullable=False)
    is_final_status = sa.Column(sa.Boolean, nullable=False, default=False)
    error = sa.Column(JSONB, nullable=True)
    comment = sa.Column(JSONB, nullable=True)

    @classmethod
    def email_report_successful(cls, email_id: str):
        with get_db_session() as db_session:
            result = (
                db_session.query(sa.func.count(cls.recipient.distinct()))
                .filter(
                    sa.and_(
                        cls.email_id == email_id,
                        cls.status == EmailDispatchStatusEnum.successful.value,
                    )
                )
                .scalar()
            )
        return result

    @classmethod
    def email_report(cls, email_id: str):
        with get_db_session() as db_session:
            result = (
                db_session.query(sa.func.count(cls.recipient.distinct()))
                .filter(sa.and_(cls.email_id == email_id))
                .scalar()
            )
        return result
