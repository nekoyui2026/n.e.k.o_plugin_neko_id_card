# -*- coding: utf-8 -*-
"""猫娘身份证 · N.E.K.O. 插件

入口：generate_id_card
参数：name / race / age / self_call / avatar_path / side / out_name
返回：生成好的 PNG 路径（正面 / 反面 / 正反两张）
"""
from __future__ import annotations

import os
import tempfile

from plugin.sdk.plugin import NekoPluginBase, Ok, neko_plugin, plugin_entry

from .card import render_back, render_card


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
        description="为指定猫娘生成身份证，默认正反两面：正面为人像信息，反面为签发信息与注意事项",
    )
    async def generate_id_card(
        self,
        name: str = "YUI",
        race: str = "猫娘",
        age: str = "15",
        self_call: str = "本喵",
        avatar_path: str = "",
        side: str = "both",
        out_name: str = "",
        **_,
    ):
        safe = "".join(ch for ch in str(name) if ch.isalnum() or ch in "-_") or "neko"
        base = out_name or f"id_card_{safe}"
        if base.lower().endswith(".png"):
            base = base[:-4]
        out_dir = _output_dir(self)

        front_path = os.path.join(out_dir, f"{base}_front.png")
        back_path = os.path.join(out_dir, f"{base}_back.png")
        made = []

        try:
            if side in ("front", "both"):
                render_card(
                    name=str(name),
                    race=str(race),
                    age=str(age),
                    self_call=str(self_call),
                    avatar_path=avatar_path or None,
                    out_path=front_path,
                )
                made.append(front_path)
            if side in ("back", "both"):
                render_back(name=str(name), out_path=back_path)
                made.append(back_path)
        except Exception as exc:  # 渲染失败要明确报回去，而不是静默
            self.logger.exception("生成猫娘身份证失败")
            return Ok({"success": False, "message": f"生成失败：{exc}"})

        return Ok(
            {
                "success": True,
                "image_paths": made,
                "image_path": made[0] if made else "",
                "name": name,
                "message": f"{name} 的身份证生成好了，共 {len(made)} 张：{'、'.join(made)}",
            }
        )
