#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ian Xu <https://github.com/ianxu4>
# SPDX-License-Identifier: BSD-3-Clause

import pathlib
import re


def rename_files(re_pattern: str, re_replace: str, dirpath: str):
    pathdir = pathlib.Path(dirpath)
    if not pathdir.is_dir():
        print(f'{dirpath} is not a directory')
        return

    for file in pathdir.iterdir():
        old_name = file.name
        new_name = re.sub(re_pattern, re_replace, old_name)
        if new_name is not old_name:
            print(f'{new_name} <= {old_name}')
            file.rename(file.parent / new_name)
    pass

