#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ian Xu <https://github.com/ianxu4>
# SPDX-License-Identifier: BSD-3-Clause
import time
from datetime import datetime
from typing import List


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


def datetimeMsStr(dt=None):
    """datetime: 1990-12-31 23:59:00.001  (1990-12-31 23:59:00.001456)"""
    return _datetime_format(dt, '%Y-%m-%d %H:%M:%S.%f')[:-3]


class Stopwatch:
    def __init__(self):
        self._t0 = 0
        self._tp = 0
        self._t_list = []
        self._running = False
        self._pausing = False

    def reset(self):
        self._t_list = []

    def start(self):
        if not self._running:
            self._running = True
            self._t0 = time.time()
        elif self._pausing:
            self._pausing = False
            self._t0 += time.time() - self._tp

    def stop(self):
        if self._running:
            self._running = False
            self._pausing = False
            self._t_list.append(time.time() - self._t0)

    def pause(self):
        if self._running:
            if not self._pausing:
                self._pausing = True
                self._tp = time.time()

    def count(self):
        if self._running:
            self._t_list.append(time.time() - self._t0)

    def get_times(self) -> List[float]:
        if self._running:
            if self._pausing:
                return [*self._t_list, self._tp - self._t0]
            else:
                return [*self._t_list, time.time() - self._t0]
        else:
            return self._t_list


class TimeoutWatch:
    def __init__(self, timeout_s):
        self.t0 = time.time()
        self.timeout_s = timeout_s

    def reset(self):
        self.t0 = time.time()

    def is_timeout(self):
        return (time.time() - self.t0) > self.timeout_s
