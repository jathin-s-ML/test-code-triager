class ErrorUnderstanding:
    """Simple model that *omits* the `search_strategy` attribute on purpose.

    Other code will assume `search_strategy` exists and attempt to read it,
    leading to an AttributeError.
    """

    def __init__(self, error_type: str, language: str) -> None:
        self.error_type = error_type
        self.language = language
        # NOTE: search_strategy is intentionally NOT defined here.

