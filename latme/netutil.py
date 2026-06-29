#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ian Xu <https://github.com/ianxu4>
# SPDX-License-Identifier: BSD-3-Clause
import socket


def is_opened_tcp_port(ip: str, port: int, timeout_s=2):
    sk = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sk.settimeout(timeout_s)
    try:
        sk.connect((ip, port))
    except Exception:
        return False

    sk.close()
    return True


def is_opened_udp_port(ip: str, port: int, timeout_s=2):
    sk = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sk.settimeout(timeout_s)
    try:
        sk.connect((ip, port))
        sk.close()
        return True
    except Exception:
        return False

