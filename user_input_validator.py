class UserInputValidator:
    """Validates user input and extracts positive integers."""

    def validate_positive_integers(self, values: list[str]) -> list[int]:
        """Return a list containing only valid positive integers."""
        positive_integers = []

        for value in values:
            try:
                number = int(value)

                if number > 0:
                    positive_integers.append(number)

            except ValueError:
                continue

        return positive_integers
    
    def display_validation_message(self, results: list[int]) -> None:
        """Display a message after validation."""
        print(f"Validation completed. Found {len(results)} positive integers.")