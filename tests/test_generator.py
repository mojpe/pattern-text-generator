import pytest

from pattern_generator import generate


@pytest.mark.parametrize(
    ("pattern", "count", "expected"),
    [
        pytest.param("S", 1, "Soft.", id="one_word_has_no_and"),
        pytest.param("T", 1, "Tough.", id="one_tough_word"),
        pytest.param("ST", 2, "Soft and tough.", id="two_words_have_no_comma"),
        pytest.param("STS", 3, "Soft, tough and soft.", id="three_words"),
        pytest.param("STS", 4, "Soft, tough, soft and soft.", id="pattern_wraps"),
        pytest.param(
            "ST", 5, "Soft, tough, soft, tough and soft.", id="pattern_wraps_twice"
        ),
        pytest.param(
            "SSTT",
            6,
            "Soft, soft, tough, tough, soft and soft.",
            id="pattern_wraps_mid_cycle",
        ),
        pytest.param("T", 3, "Tough, tough and tough.", id="single_letter_repeats"),
        pytest.param("STTS", 2, "Soft and tough.", id="pattern_cut_short"),
    ],
)
def test_generate(pattern, count, expected):
    assert generate(pattern, count) == expected


@pytest.mark.parametrize(
    "pattern",
    [
        pytest.param("", id="empty"),
        pytest.param("STX", id="unknown_letter"),
        pytest.param("st", id="lowercase"),
        pytest.param("S T", id="whitespace"),
        pytest.param("STS ", id="trailing_whitespace"),
    ],
)
def test_generate_rejects_invalid_pattern(pattern):
    with pytest.raises(ValueError, match="only S and T"):
        generate(pattern, 1)


@pytest.mark.parametrize(
    "count",
    [
        pytest.param(0, id="zero"),
        pytest.param(-1, id="negative"),
    ],
)
def test_generate_rejects_non_positive_count(count):
    with pytest.raises(ValueError, match="must be positive"):
        generate("STS", count)


@pytest.mark.parametrize(
    ("pattern", "count", "message"),
    [
        pytest.param(None, 1, "Pattern must be a string", id="pattern_none"),
        pytest.param(123, 1, "Pattern must be a string", id="pattern_int"),
        pytest.param("STS", 2.5, "Count must be an integer", id="count_float"),
        pytest.param("STS", True, "Count must be an integer", id="count_bool"),
        pytest.param("STS", "2", "Count must be an integer", id="count_string"),
    ],
)
def test_generate_rejects_wrong_types(pattern, count, message):
    with pytest.raises(TypeError, match=message):
        generate(pattern, count)
