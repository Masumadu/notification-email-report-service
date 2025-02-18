import uuid
from datetime import date as ddate
from datetime import datetime
from typing import Optional, Union

from fastapi import Query
from pydantic import BaseModel
from quantum_notify_auth.constants import SortOrderEnum


class QuerySchema(BaseModel):
    keyword: Union[str, None] = Query(None)
    date: Union[ddate, None] = Query(None)
    min_date: Union[ddate, None] = Query(None)
    max_date: Union[ddate, None] = Query(None)
    date_column: Union[str, None] = Query(None)
    sort_order: Union[SortOrderEnum, None] = Query(SortOrderEnum.desc)
    sort_by: Union[str, None] = Query("created_at")


class DeliveryReportSchema(BaseModel):
    id: uuid.UUID
    user_id: str
    email_id: str
    batch_id: str
    recipient: str
    route: str
    submit_date: datetime
    status: str
    is_final_status: bool
    error: Union[str, None]
    comment: Union[str, None]
    created_at: datetime
    created_by: str
    updated_at: datetime
    updated_by: str
    is_deleted: bool
    deleted_by: Optional[str]
    deleted_at: Optional[datetime]

    class Config:
        orm_mode = True


class SmsReportSchema(BaseModel):
    id: uuid.UUID
    email_id: str
    batch_id: str
    success_count: Union[int, None]
    failure_count: Union[int, None]
    created_at: datetime
    created_by: str
    updated_at: datetime
    updated_by: str
    is_deleted: bool
    deleted_by: Optional[str]
    deleted_at: Optional[datetime]

    class Config:
        orm_mode = True


class CallbackHistorySchema(BaseModel):
    id: uuid.UUID
    email_id: str
    url: str
    status_code: int
    is_successful: bool
    retry_count: int
    error: Union[str, None]
    comment: Union[str, None]
    created_at: datetime
    created_by: str
    updated_at: datetime
    updated_by: str
    is_deleted: bool
    deleted_by: Optional[str]
    deleted_at: Optional[datetime]

    class Config:
        orm_mode = True
