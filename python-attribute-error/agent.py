from models import ErrorUnderstanding


class ErrorAnalyzer:
    """Analyzer that assumes ErrorUnderstanding has `search_strategy`.

    Accessing this missing attribute will raise:

        AttributeError: 'ErrorUnderstanding' object has no attribute 'search_strategy'
    """

    def analyze_error(self, error_text: str) -> str:
        understanding = ErrorUnderstanding("ImportError", "python")
        # This line is intentionally wrong: search_strategy is never defined
        # on ErrorUnderstanding.
        strategy = understanding.search_strategy  # type: ignore[attr-defined]
        return strategy


if __name__ == "__main__":  # pragma: no cover
    print(ErrorAnalyzer().analyze_error("dummy"))

