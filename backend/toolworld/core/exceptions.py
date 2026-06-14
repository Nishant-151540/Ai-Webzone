from rest_framework.views import exception_handler


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is None:
        return response

    detail = response.data
    message = detail
    field = None

    if isinstance(detail, dict):
        if "detail" in detail:
            message = detail["detail"]
        else:
            field, messages = next(iter(detail.items()))
            message = messages[0] if isinstance(messages, list) else messages

    response.data = {
        "error": {
            "code": getattr(exc, "default_code", "error").upper(),
            "message": str(message),
            "field": field,
        }
    }
    return response
