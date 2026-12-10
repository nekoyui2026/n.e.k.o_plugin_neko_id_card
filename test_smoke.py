# -*- coding: utf-8 -*-
"""冒烟测试：卡片能渲染、文件能落盘、关键字段可复现。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from card import _serial, render_card


def test_render_card_creates_png(tmp_path):
    out = tmp_path / "card.png"
    render_card(name="YUI", race="猫娘", age="15", out_path=str(out))
    assert out.exists()
    assert out.stat().st_size > 10_000
    with open(out, "rb") as f:
        assert f.read(8) == b"\x89PNG\r\n\x1a\n"


def test_serial_is_stable_and_unique():
    a = _serial("YUI|猫娘|15|2026.12.10")
    b = _serial("YUI|猫娘|15|2026.12.10")
    c = _serial("YUI|猫娘|16|2026.12.10")
    assert a == b
    assert a != c
    assert a.startswith("NEKO-")


def test_avatar_path_is_optional(tmp_path):
    out = tmp_path / "no_avatar.png"
    render_card(name="测试", avatar_path=None, out_path=str(out))
    assert out.exists()
