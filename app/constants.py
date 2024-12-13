import enum

# App Environment
TESTING_ENVIRONMENT = "testing"
PRODUCTION_ENVIRONMENT = "production"
UAT_ENVIRONMENT = "uat"
DEVELOPMENT_ENVIRONMENT = "development"


class SortOrderEnum(enum.Enum):
    asc = "asc"
    desc = "desc"


EMAIL_DISPATCH_FEEDBACK = "EMAIL_DISPATCH_FEEDBACK"


class FeedbackStatusEnum(enum.Enum):
    delivered = "delivered"
    server_error = "server_error"
    not_delivered = "not_delivered"
    sent = "sent"


class EmailStatusEnum(enum.Enum):
    successful = "successful"
    failed = "failed"
