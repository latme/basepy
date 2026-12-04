#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ian Xu <https://github.com/ianxu4>
# SPDX-License-Identifier: BSD-3-Clause

def bit_msk(n):
    return 1 << n


def bit_set(val, n):
    return val | bit_msk(n)


def bit_clr(val, n):
    return val - (val & bit_msk(n))


def bit_is_set(val, n):
    return (val & bit_msk(n)) != 0


def bit_is_clr(val, n):
    return (val & bit_msk(n)) == 0


def bits_msk(n):
    return (1 << n) - 1


def bits_msk2(m, n):
    return bits_msk(m - n + 1) << n


def bitf_val(val, pos, bw):
    return (val >> pos) & bits_msk(bw)


def bitf_upd(val, pos, bw, f_val):
    f_msk = bits_msk2(pos + bw - 1, pos)
    return (val - (val & f_msk)) | ((f_val << pos) & f_msk)
