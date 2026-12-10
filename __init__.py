# -*- coding: utf-8 -*-
"""猫娘身份证 · N.E.K.O. 插件

入口：generate_id_card
参数：name / race / age / self_call / avatar_path / out_name
返回：生成好的 PNG 路径与证件号
"""
from __future__ import annotations

import os
import tempfile

from plugin.sdk.plugin import NekoPluginBase, Ok, neko_plugin, plugin_entry

from .card import render_card


def _output_dir(plugin) -> str:
    """优先用插件自己的 data 目录，拿不到就退回临时目录。"""
    for attr in ("data_dir", "data_path", "storage_dir"):
        value = getattr(plugin, attr, None)
        if isinstance(value, str) and value:
            path = value
            break
    else:
        path = os.path.join(tempfile.gettempdir(), "neko_id_card")
    os.makedirs(path, exist_ok=True)
    return path


@neko_plugin
class NekoIdCardPlugin(NekoPluginBase):
    @plugin_entry(
        id="generate_id_card",
        name="生成猫娘身份证",
        description="为指定猫娘生成一张身份证卡片，可传自定义头像路径",
    )
    async def generate_id_card(
        self,
        name: str = "YUI",
        race: str = "猫娘",
        age: str = "15",
        self_call: str = "本喵",
        avatar_path: str = "",
        out_name: str = "",
        **_,
    ):
        safe = "".join(ch for ch in str(name) if ch.isalnum() or ch in "-_") or "neko"
        filename = out_name or f"id_card_{safe}.png"
        if not filename.lower().endswith(".png"):
            filename += ".png"
        out_path = os.path.join(_output_dir(self), filename)

        try:
            render_card(
                name=str(name),
                race=str(race),
                age=str(age),
                self_call=str(self_call),
                avatar_path=avatar_path or None,
                out_path=out_path,
            )
        except Exception as exc:  # 渲染失败要明确报回去，而不是静默
            self.logger.exception("生成猫娘身份证失败")
            return Ok({"success": False, "message": f"生成失败：{exc}"})

        return Ok(
            {
                "success": True,
                "image_path": out_path,
                "name": name,
                "message": f"{name} 的身份证生成好了，在 {out_path}",
            }
        )
