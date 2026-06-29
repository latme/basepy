#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ian Xu <https://github.com/ianxu4>
# SPDX-License-Identifier: BSD-3-Clause
import sys
import pathlib

ROOTDIR = pathlib.Path(__file__).parent.parent
sys.path.append(str(ROOTDIR))

from latme import runner


if __name__ == '__main__':
    print(ROOTDIR)
    pass
