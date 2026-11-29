def validate_input(
    user_input: str,
    valid_options: set[str] | None = None, 
    expected_count: int | None = None,
) -> bool:

    if not user_input.strip():
        return False

    if valid_options is not None:
        return user_input.strip() in valid_options

    if expected_count is not None:
        elements = [ element.strip() for element in user_input.split(",")]

        for element in elements:
            if not element:
                return False

        if len(elements) != expected_count:
            return False

        if len(set(elements)) != len(elements):
            return False

    return True



