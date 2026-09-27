#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ian Xu <https://github.com/ianxu4>
# SPDX-License-Identifier: BSD-3-Clause
import abc
import re
import socket
import threading
from typing import Optional
from . import dtutil
try:
    import paramiko
except ImportError:
    paramiko = None
try:
    import serial
except ImportError:
    serial = None


__re_ansi_escape_bytes = re.compile(rb'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')


def remove_ansi_escape_bytes(data: bytes) -> bytes:
    return __re_ansi_escape_bytes.sub(b'', data).replace(b'\r', b'')


class RunnerBase(abc.ABC):
    def __init__(self, logfile):
        self._logfile_fd = None
        self._logfile_next_write_timestamp = True
        self._logfile_lock = threading.Lock()
        self._recv_buf_data = ''
        self._recv_buf_lock = threading.Lock()
        self._recv_thread = None

        if logfile is not None:
            self._logfile_fd = open(logfile, 'a', newline='')

    @abc.abstractmethod
    def is_connected(self):
        pass

    @abc.abstractmethod
    def connect(self) -> None:
        pass

    @abc.abstractmethod
    def close(self):
        pass

    @abc.abstractmethod
    def send(self, string: str) -> None:
        pass

    def recv(self, wait: str = None, timeout_s: int = None) -> str:
        if wait is None:
            data = self._recv_buf_data
            with self._recv_buf_lock:
                self._recv_buf_data = ''
            return data

        tw = None
        if timeout_s is not None:
            tw = dtutil.TimeoutWatch(timeout_s)

        while True:
            idx = self._recv_buf_data.rfind(wait)
            if idx >= 0:
                idx += len(wait)
                data = self._recv_buf_data[:idx]
                with self._recv_buf_lock:
                    self._recv_buf_data = self._recv_buf_data[idx:]
                return data

            if tw is not None and tw.is_timeout():
                raise TimeoutError

            pass

    def write_log(self, string):
        if self._logfile_fd is None:
            return

        with self._logfile_lock:
            for line in string.splitlines(keepends=True):
                if self._logfile_next_write_timestamp:
                    self._logfile_fd.write(f'[{dtutil.datetimeMsStr()}]')
                    self._logfile_next_write_timestamp = False

                self._logfile_fd.write(line)
                self._logfile_next_write_timestamp = line.endswith('\n')
            self._logfile_fd.flush()


class RunnerTCP(RunnerBase):
    def __init__(self, ip: str, port: int, logfile: str = None):
        super().__init__(logfile)
        self.ip = ip
        self.port = port
        self.name = 'tcp %s:%d' % (ip, port)

        self.sock: Optional[socket.socket] = None
        self._connected = False

    def is_connected(self):
        return self._connected

    def connect(self):
        if self.is_connected():
            return

        # create connect
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.connect((self.ip, self.port))
        self._connected = True

        # create shell
        self.write_log(f'======= CONNECTED {self.name} =======\n')

        # empty recv buf
        self._recv_buf_data = ''

        # create and start receive thread
        self._recv_thread = threading.Thread(target=self._recv_thread_main_loop, daemon=True)
        self._recv_thread.start()

    def close(self):
        if not self.is_connected():
            return

        self.write_log(f'======= CLOSE {self.name} =======\n')
        self.sock.close()
        self._recv_thread.join()

    def send(self, string: str):
        self.sock.sendall(string.encode(errors='ignore'))

    def _recv_thread_main_loop(self):
        while True:
            raw_bytes_data = self.sock.recv(1024)
            if raw_bytes_data == b'':
                self._connected = False
                self.write_log(f'======= DISCONNECTED {self.name} =======\n')
                break

            bytes_data = remove_ansi_escape_bytes(raw_bytes_data)
            chars_data = bytes_data.decode(errors='ignore')
            with self._recv_buf_lock:
                self._recv_buf_data += chars_data

            self.write_log(chars_data)


class RunnerSSH(RunnerBase):
    def __init__(self, ip: str, port: int = 22, username: str = 'root', password: str = '',
                 priv_key_path: str = None, logfile: str = None):
        super().__init__(logfile)
        self.ip = ip
        self.port = port
        self.username = username
        self.password = password
        self.key_path = priv_key_path

        self.name = 'ssh %s:%d' % (ip, port)

        self.ssh = paramiko.SSHClient()
        self.ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        self.chan: Optional[paramiko.Channel] = None

    def is_connected(self):
        ret = self.ssh.get_transport()
        return ret is not None and ret.is_active()

    def connect(self):
        if self.is_connected():
            return

        # create connect
        if self.key_path is None:
            self.ssh.connect(self.ip, self.port, self.username, self.password)
        else:
            private_key = paramiko.PKey.from_private_key_file(self.key_path)
            self.ssh.connect(self.ip, self.port, self.username, pkey=private_key)

        # create shell
        self.chan = self.ssh.invoke_shell()
        self.write_log(f'======= CONNECTED {self.name} =======\n')

        # empty recv buf
        self._recv_buf_data = ''

        # create and start receive thread
        self._recv_thread = threading.Thread(target=self._recv_thread_main_loop, daemon=True)
        self._recv_thread.start()

    def close(self):
        if not self.is_connected():
            return

        self.write_log(f'======= CLOSE {self.name} =======\n')
        self.ssh.close()
        self._recv_thread.join()

    def send(self, string: str):
        self.chan.send(string.encode(errors='ignore'))

    def _recv_thread_main_loop(self):
        while True:
            raw_bytes_data = self.chan.recv(1024)
            if raw_bytes_data == b'':
                self.write_log(f'======= DISCONNECTED {self.name} =======\n')
                break

            bytes_data = remove_ansi_escape_bytes(raw_bytes_data)
            chars_data = bytes_data.decode(errors='ignore')
            with self._recv_buf_lock:
                self._recv_buf_data += chars_data

            self.write_log(chars_data)


class RunnerSerial(RunnerBase):
    def __init__(self, port: str, baudrate: int = 115200, parity=None, stopbits=None,
                 logfile: str = None):
        if parity is None:
            parity = serial.PARITY_NONE
        if stopbits is None:
            stopbits = serial.STOPBITS_ONE

        super().__init__(logfile)
        self.ser = serial.Serial()
        self.ser.port = port
        self.ser.parity = parity
        self.ser.baudrate = baudrate
        self.ser.stopbits = stopbits

        self.name = 'serial %s (%d)' % (port, baudrate)
        self._connected = False

    def is_connected(self):
        return self._connected

    def connect(self):
        if self.is_connected():
            return

        # create connect
        self.ser.open()
        self._connected = True

        # create shell
        self.write_log(f'======= CONNECTED {self.name} =======\n')

        # empty recv buf
        self._recv_buf_data = ''

        # create and start receive thread
        self._recv_thread = threading.Thread(target=self._recv_thread_main_loop, daemon=True)
        self._recv_thread.start()

    def close(self):
        if not self.is_connected():
            return

        self.write_log(f'======= CLOSE {self.name} =======\n')
        self.ser.close()
        self._recv_thread.join()

    def send(self, string: str):
        self.ser.write(string.encode(errors='ignore'))

    def _recv_thread_main_loop(self):
        while True:
            raw_bytes_data = self.ser.read(1)
            raw_bytes_data += self.ser.read_all()
            if raw_bytes_data == b'':
                self._connected = False
                self.write_log(f'======= DISCONNECTED {self.name} =======\n')
                break

            bytes_data = remove_ansi_escape_bytes(raw_bytes_data)
            chars_data = bytes_data.decode(errors='ignore')
            with self._recv_buf_lock:
                self._recv_buf_data += chars_data

            self.write_log(chars_data)
