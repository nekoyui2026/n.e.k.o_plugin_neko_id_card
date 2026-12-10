# -*- coding: utf-8 -*-
"""冒烟测试：卡片能渲染、文件能落盘、证件号符合 18 位校验规则。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from card import _id_number, render_card


def test_render_card_creates_png(tmp_path):
    out = tmp_path / "card.png"
    render_card(name="YUI", race="猫娘", age="15", out_path=str(out))
    assert out.exists()
    assert out.stat().st_size > 10_000
    with open(out, "rb") as f:
        assert f.read(8) == b"\x89PNG\r\n\x1a\n"


def test_id_number_format():
    no = _id_number("YUI", "15", "2026.12.10")
    assert len(no) == 18
    assert no.isdigit() or (no[:17].isdigit() and no[17] in "0123456789X")
    assert no.startswith("990101")


def test_id_number_stable_and_unique():
    a = _id_number("YUI", "15", "2026.12.10")
    b = _id_number("YUI", "15", "2026.12.10")
    c = _id_number("YUI", "16", "2026.12.10")
    assert a == b
    assert a != c


def test_avatar_path_is_optional(tmp_path):
    out = tmp_path / "no_avatar.png"
    render_card(name="测试", avatar_path=None, out_path=str(out))
    assert out.exists()
