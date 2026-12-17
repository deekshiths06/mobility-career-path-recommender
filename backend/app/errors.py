class AppError(Exception):
    status_code = 503
    code = "app_error"

    def __init__(self, message: str, detail: str | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.detail = detail


class DatasetUnavailableError(AppError):
    code = "dataset_unavailable"


class ModelUnavailableError(AppError):
    code = "model_unavailable"


class CareerNotFoundError(AppError):
    status_code = 404
    code = "career_not_found"


class RecommendationInfeasibleError(AppError):
    status_code = 422
    code = "recommendation_infeasible"


class AuthenticationError(AppError):
    status_code = 401
    code = "authentication_required"


class InvalidTokenError(AppError):
    status_code = 401
    code = "invalid_token"


class DuplicateEmailError(AppError):
    status_code = 409
    code = "email_already_registered"


class InvalidCredentialsError(AppError):
    status_code = 401
    code = "invalid_credentials"


class ProfileNotFoundError(AppError):
    status_code = 422
    code = "profile_not_found"


class ChatUnavailableError(AppError):
    status_code = 503
    code = "chat_unavailable"


class ChatProviderError(AppError):
    status_code = 502
    code = "chat_provider_error"


class ChatRateLimitError(AppError):
    status_code = 429
    code = "chat_rate_limit"
