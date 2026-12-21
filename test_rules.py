import pytest

from rules import can_register, team_status

# ------------------------------------------------------------
# YOUR TEST CASES
# Each line is one test case (see 2.2 in the workbook).
# Write the inputs, then the expected result, then # and the case ID.
# Add TC1-TC2 to LIMIT_CASES and TC3-TC4 to SPECIAL_CASES.
# ------------------------------------------------------------

# can_register(members, has_designer, hours_before_start)  ->  True or False
LIMIT_CASES = [
    (4, True, 72, True),  # example: normal team
    # add TC1 and TC2 here, one per line
]

# team_status(members, hours_since_drop)  ->  "active", "waiting" or "cancelled"
SPECIAL_CASES = [
    (3, 5, "active"),  # example: team still has enough members
    # add TC3 and TC4 here, one per line
]


# Don't change anything below this line.


@pytest.mark.parametrize("members, has_designer, hours_before_start, expected", LIMIT_CASES)
def test_limits(members: int, has_designer: bool, hours_before_start: int, expected: bool) -> None:
    # Arrange: the values come from one line in the list above
    # Act
    result = can_register(members, has_designer, hours_before_start)
    # Assert
    assert result is expected


@pytest.mark.parametrize("members, hours_since_drop, expected", SPECIAL_CASES)
def test_special_rule(members: int, hours_since_drop: int, expected: str) -> None:
    # Arrange: the values come from one line in the list above
    # Act
    result = team_status(members, hours_since_drop)
    # Assert
    assert result == expected
