#!/usr/bin/python3
# SPDX-FileCopyrightText: 2026 Ian Xu <https://github.com/ianxu4>
# SPDX-License-Identifier: BSD-3-Clause

from datetime import datetime


def _datetime_format(dt, fmt):
    if dt is None:
        dt = datetime.now()
    return dt.strftime(fmt)


def dateStr(dt=None):
    """date: 1990-12-31  (1990-12-31 23:59:00)"""
    return _datetime_format(dt, '%Y-%m-%d')


def timeName(dt=None):
    """time: 235900  (1990-12-31 23:59:00)"""
    return _datetime_format(dt, '%H%M%S')


def timeNameM(dt=None):
    """time: 2359  (1990-12-31 23:59:00)"""
    return _datetime_format(dt, '%H%M')


def timeNameH(dt=None):
    """time: 23  (1990-12-31 23:59:00)"""
    return _datetime_format(dt, '%H')


def timeStr(dt=None):
    """time: 23:59:00  (1990-12-31 23:59:00)"""
    return _datetime_format(dt, '%H:%M:%S')


def dateName(dt=None):
    """date: 19901231  (1990-12-31 23:59:00)"""
    return _datetime_format(dt, '%Y%m%d')


def dateNameM(dt=None):
    """date: 199012  (1990-12-31 23:59:00)"""
    return _datetime_format(dt, '%Y%m')


def dateNameY(dt=None):
    """date: 1990  (1990-12-31 23:59:00)"""
    return _datetime_format(dt, '%Y')


def datetimeStr(dt=None):
    """datetime: 1990-12-31 23:59:00  (1990-12-31 23:59:00)"""
    return _datetime_format(dt, '%Y-%m-%d %H:%M:%S')


def datetimeName(dt=None):
    """datetime: 19901231_235900  (1990-12-31 23:59:00)"""
    return _datetime_format(dt, '%Y%m%d_%H%M%S')
