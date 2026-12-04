#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ian Xu <https://github.com/ianxu4>
# SPDX-License-Identifier: BSD-3-Clause

BM1  = 0x01
BM2  = 0x03
BM3  = 0x07
BM4  = 0x0f
BM5  = 0x1f
BM6  = 0x3f
BM7  = 0x7f
BM8  = 0xff
BM9  = 0x01ff
BM10 = 0x03ff
BM11 = 0x07ff
BM12 = 0x0fff
BM13 = 0x1fff
BM14 = 0x3fff
BM15 = 0x7fff
BM16 = 0xffff
BM17 = 0x0001ffff
BM18 = 0x0003ffff
BM19 = 0x0007ffff
BM20 = 0x000fffff
BM21 = 0x001fffff
BM22 = 0x003fffff
BM23 = 0x007fffff
BM24 = 0x00ffffff
BM25 = 0x01ffffff
BM26 = 0x03ffffff
BM27 = 0x07ffffff
BM28 = 0x0fffffff
BM29 = 0x1fffffff
BM30 = 0x3fffffff
BM31 = 0x7fffffff
BM32 = 0xffffffff
BM33 = 0x00000001ffffffff
BM34 = 0x00000003ffffffff
BM35 = 0x00000007ffffffff
BM36 = 0x0000000fffffffff
BM37 = 0x0000001fffffffff
BM38 = 0x0000003fffffffff
BM39 = 0x0000007fffffffff
BM40 = 0x000000ffffffffff
BM41 = 0x000001ffffffffff
BM42 = 0x000003ffffffffff
BM43 = 0x000007ffffffffff
BM44 = 0x00000fffffffffff
BM45 = 0x00001fffffffffff
BM46 = 0x00003fffffffffff
BM47 = 0x00007fffffffffff
BM48 = 0x0000ffffffffffff
BM49 = 0x0001ffffffffffff
BM50 = 0x0003ffffffffffff
BM51 = 0x0007ffffffffffff
BM52 = 0x000fffffffffffff
BM53 = 0x001fffffffffffff
BM54 = 0x003fffffffffffff
BM55 = 0x007fffffffffffff
BM56 = 0x00ffffffffffffff
BM57 = 0x01ffffffffffffff
BM58 = 0x03ffffffffffffff
BM59 = 0x07ffffffffffffff
BM60 = 0x0fffffffffffffff
BM61 = 0x1fffffffffffffff
BM62 = 0x3fffffffffffffff
BM63 = 0x7fffffffffffffff
BM64 = 0xffffffffffffffff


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
