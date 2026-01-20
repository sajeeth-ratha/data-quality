# dq/exceptions.py

class DataQualityError(Exception):
    """Raised when data quality checks fail."""

    def __init__(self, dataset_name: str, errors: dict):
        self.dataset_name = dataset_name
        self.errors = errors
        super().__init__(self._format_message())

    def _format_message(self) -> str:
        lines = [f"Data quality checks failed for dataset '{self.dataset_name}':"]
        for check_name, details in self.errors.items():
            lines.append(f"- {check_name}: {details}")
        return "\n".join(lines)
