Bug Reproduction Report — TC3 (GRACE_HOURS = 0)
Reporter: Zaid Al-Zuwaid (QA Tester)
Date verified: 2026-12-23 (Asia/Riyadh)
Tracking issue: #1 
Repository tested: https://github.com/RKN-702/rp05-final-hackathon-misbar2
Branch / commit tested: main @ a129940fcc7195cc5fe4208a3b6daf429707a9ce (matches teacher starter Twqedu/rp05-final-hackathon @ 768736c2b3c528b2ab47d243fac23e99796c6882)
Affected file & line: rules.py, line 6 (GRACE_HOURS = 0)
Affected function: team_status(members, hours_since_drop) (rules.py, lines 22–33)
Environment: Python 3.13.18, pytest 9.0.3 (Linux)
Summary
A team that drops below MIN_MEMBERS (3) is immediately marked "cancelled" even when fewer than 24 hours have passed since the drop. This bug is reproducible directly on the teacher's starter template currently on main.
The two existing starter examples in test_rules.py ((4, True, 72, True) and (3, 5, "active")) both pass, so they do not detect this defect.
Faulty Code (rules.py, line 6)
MIN_MEMBERS = 3
MAX_MEMBERS = 5
SIGNUP_CLOSES_HOURS_BEFORE = 48
GRACE_HOURS = 0  # line 6 — should be 24
Expected vs. Actual Results
Case
Call
Expected
Actual (on main)
Status
TC3 (primary)
team_status(2, 23)
"waiting"
"cancelled"
FAIL
Additional check
team_status(2, 0)
"waiting"
"cancelled"
FAIL
TC4 (boundary)
team_status(2, 24)
"cancelled"
"cancelled"
PASS
Active check
team_status(3, 23)
"active"
"active"
PASS

Steps to Reproduce
Ensure you are on the unmodified main commit (a129940fcc7195cc5fe4208a3b6daf429707a9ce, SHA-256 of rules.py: 2c5e80861752d1f54f647f81b20d171e19e8946ee448302301d81f66f70c84c5).
Run:
python3 -c "from rules import team_status; print(repr(team_status(2, 23)))"
Observed Output
'cancelled'
Expected output: 'waiting'.
Pytest Reproduction Output
Running a focused TC3 assertion (assert team_status(2, 23) == "waiting") against main's rules.py:
test_repro_tc3.py::test_tc3_grace_period_before_24_hours FAILED          [100%]

=================================== FAILURES ===================================
____________________ test_tc3_grace_period_before_24_hours _____________________

    def test_tc3_grace_period_before_24_hours():
        """TC3: A team with 2 members, 23 hours after a drop, must still be waiting."""
>       assert team_status(2, 23) == "waiting"
E       AssertionError: assert 'cancelled' == 'waiting'
E         
E         - waiting
E         + cancelled

test_repro_tc3.py:6: AssertionError
============================== 1 failed in 0.04s ===============================
Baseline starter tests on the same rules.py:
test_rules_starter.py::test_limits[4-True-72-True] PASSED                [ 50%]
test_rules_starter.py::test_special_rule[3-5-active] PASSED              [100%]

============================== 2 passed in 0.04s ===============================
Root Cause & Handoff
Because GRACE_HOURS is set to 0 on line 6 of rules.py, the condition if hours_since_drop < GRACE_HOURS: (line 31) is always False for any non-negative hours_since_drop, so team_status falls through and returns "cancelled".
Recommended fix (Software Developer — fix-abdulaziz): Change only line 6 of rules.py from GRACE_HOURS = 0 to GRACE_HOURS = 24, and link the fix PR with Closes #<real-issue-number>.
Regression test (QA Engineer — tests-ziyad): Verify TC3 (2, 23, "waiting") and TC4 (2, 24, "cancelled") in SPECIAL_CASES inside test_rules.py before and after the fix.
Note: This documentation file does not modify rules.py, test_rules.py, or README.md.
