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


def is_ready_for_ssh(ip: str, port: int, timeout_s=3):
    try:
        sk = socket.create_connection((ip, port), 1)
        sk.settimeout(timeout_s)
        is_ready = sk.recv(256).startswith(b'SSH-')
        sk.close()
        return is_ready
    except Exception:
        return False
