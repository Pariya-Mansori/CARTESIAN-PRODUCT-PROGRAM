def calculate_cartesian_product(
    set_a: set[str],
    set_b: set[str],
    set_c: set[str] | None = None,
) -> list[tuple[str, ...]]:

    result = []

    if set_c is None:
        for a in set_a:
            for b in set_b:
                result.append((a, b))

    else:
        for a in set_a:
            for b in set_b:
                for c in set_c:
                    result.append((a, b, c))

    return result


def display_cartesian_product(
    product: list[tuple[str, ...]]
) -> None:

    print("\nCARTESIAN PRODUCT RESULT\n")

    for index, item in enumerate(product, start=1):
        print(f"{index}. {item}")

    print("-" * 50)

    print(f"Total possible combinations: {len(product)}\n")
