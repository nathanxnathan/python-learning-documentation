import pytest

from debugging import take_magic_damage


@pytest.mark.parametrize(
    ("health", "resist", "amp", "spell_power", "expected"),
    [
        (100, 20, 1.5, 50, 45.0),
        (100, 10, 2, 20, 70),
    ],
)
def test_take_magic_damage(health, resist, amp, spell_power, expected):
    assert take_magic_damage(health, resist, amp, spell_power) == expected
