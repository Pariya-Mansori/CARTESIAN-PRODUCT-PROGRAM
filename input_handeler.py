def get_menu_choice(prompt: str) -> str:
    return input(prompt).strip()


def get_set_input(set_number: int) -> str:
    return input(
        f"Enter elements of set {set_number} (separated by commas): "
    ).strip()
