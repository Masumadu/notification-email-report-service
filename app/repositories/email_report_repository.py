from app.core.repository import SQLBaseRepository
from app.models import EmailReportModel


class EmailReportRepository(SQLBaseRepository):
    model = EmailReportModel
    object_name = "email report"
