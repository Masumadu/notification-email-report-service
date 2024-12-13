import uuid

import sqlalchemy as sa

from app.core.database import Base

from .base_model import BaseModel


class EmailReportModel(Base, BaseModel):
    __tablename__ = "email_reports"
    id = sa.Column(sa.UUID, primary_key=True, default=uuid.uuid4)
    user_id = sa.Column(sa.String, nullable=False)
    email_id = sa.Column(sa.String, nullable=False, index=True)
    batch_id = sa.Column(sa.String, nullable=True, index=True)
    webhook_url = sa.Column(sa.String, nullable=True)
    success_count = sa.Column(sa.Integer, nullable=True)
    failure_count = sa.Column(sa.Integer, nullable=True)
