#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ian Xu <https://github.com/ianxu4>
# SPDX-License-Identifier: BSD-3-Clause
import subprocess


class ServerBmc:
    OFF = 0
    ON  = 1

    def __init__(self, ip: str, port: int = 623, username: str = 'admin', password: str = ''):
        self.ip = ip
        self.port = port
        self.username = username
        self.password = password

    def do_command(self, cmd: str):
        cmdline = f'ipmitool -I lanplus -H {self.ip} -p {self.port} -U {self.username} -P {self.password}  {cmd}'
        result = subprocess.run(cmdline.split(), capture_output=True, text=True)
        return result.returncode, result.stdout

    def power_up(self):
        self.do_command('power up')

    def power_down(self):
        self.do_command('power down')

    def power_on(self):
        self.do_command('power on')

    def power_off(self):
        self.do_command('power off')

    def power_status(self):
        """return value:
        on   power on/up
        off  power off/down
        """
        errno, msg = self.do_command('power status')
        ret = msg.split()
        if ret[-1] == 'on':
            return self.ON
        return self.OFF
