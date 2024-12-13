from typing import List, TypedDict


def remove_none_fields(data: dict):
    data = {key: value for key, value in data.items() if value not in ["", None]}
    return data


class RecipientFeedback(TypedDict):
    email: str
    status: str


class FeedbackValidator(TypedDict):
    user_id: str
    email_id: str
    webhook_url: str
    feedback: List[RecipientFeedback]
