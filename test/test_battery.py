# Copyright (c) 2026 Shoma Sato
# SPDX-License-Identifier: MIT

import pytest

from battery_alert.battery_monitor import judge_battery


@pytest.mark.parametrize('level, expected', [
    (-1, 'ERROR'),
    (0, 'CRITICAL'),
    (5, 'CRITICAL'),
    (6, 'WARNING'),
    (20, 'WARNING'),
    (21, 'CAUTION'),
    (50, 'CAUTION'),
    (51, 'NORMAL'),
    (100, 'NORMAL'),
    (101, 'ERROR'),
])
def test_judge_battery(level, expected):
    assert judge_battery(level) == expected
