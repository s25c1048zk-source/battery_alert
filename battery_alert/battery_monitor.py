# Copyright (c) 2026 Shoma Sato
# SPDX-License-Identifier: MIT


def judge_battery(level):
    if level < 0 or level > 100:
        return 'ERROR'
    elif level <= 5:
        return 'CRITICAL'
    elif level <= 20:
        return 'WARNING'
    elif level <= 50:
        return 'CAUTION'
    else:
        return 'NORMAL'
