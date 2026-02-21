from crispy_tribble.logic import unique_words_sorted


def test_unique_words_sorted_deduplicates_case_insensitive() -> None:
    data = ["Apple", "banana", "APPLE", "cherry", "Banana"]

    assert unique_words_sorted(data) == ["Apple", "banana", "cherry"]


def test_unique_words_sorted_handles_empty_list() -> None:
    assert unique_words_sorted([]) == []
