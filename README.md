# 猫娘身份证 · neko_id_card

给 N.E.K.O.（猫娘计划）生成一张猫娘专属身份证卡片。

## 效果

横版 900×560 PNG，**正反两面**：

- 正面：照片、姓名、种族、年龄、自称、证件号、签发日期、防伪斜纹、印章
- 反面：签发机关、有效期限、证件号码、签发日期、注意事项、印章

- 不传头像时，自动画一只猫娘剪影
- 传 `avatar_path` 可换成角色立绘/截图

## 安装（源码开发方式）

```bash
# 1. 放进 N.E.K.O 源码插件目录
cp -r neko_id_card /path/to/N.E.K.O/plugin/plugins/

# 2. 检查
cd /path/to/N.E.K.O
uv run neko-plugin check neko_id_card

# 3. 启动 N.E.K.O 后，在插件页刷新 → 启动 → 入口点 → 触发
```

> 目录名必须与插件 ID 一致（`neko_id_card`），入口 `plugin.plugins.neko_id_card:NekoIdCardPlugin`。

## 入口参数

| 参数 | 必填 | 默认 | 说明 |
|---|---|---|---|
| `name` | 是 | — | 姓名 |
| `age` | 是 | — | 年龄 |
| `race` | 否 | 猫娘 | 种族 |
| `self_call` | 否 | 本喵 | 自称 |
| `avatar_path` | 否 | 空 | 头像图片路径，留空则画剪影 |
| `side` | 否 | both | `front` / `back` / `both` |
| `out_name` | 否 | 空 | 输出文件名前缀，默认 `id_card_<name>` |

返回：`{"success": true, "image_paths": ["..._front.png", "..._back.png"], "message": "..."}`

## 本地单独预览（不启动 N.E.K.O）

```bash
python3 card.py --name YUI --race 猫娘 --age 15 --side both --out demo.png
```

## 上架到 N.E.K.O. 插件市场

市场只接受 GitHub 仓库里审核过的代码，流程是：

1. **用官方 CLI 生成骨架**（保证 `verify.yml` / `release.yml` 和校验规则一致）：
   ```bash
   cd /path/to/N.E.K.O
   uv run neko-plugin init neko_id_card --type plugin --name "猫娘身份证"
   ```
2. **把本项目的 `card.py`、`__init__.py`、`README.md`、`tests/` 覆盖进生成目录**（`plugin.toml` 的 id/entry/version 保持一致）。
3. **本地检查**：
   ```bash
   uv run neko-plugin check neko_id_card
   ```
   必须 0 error。
4. **建 GitHub 公开空仓库**，命名建议 `n.e.k.o_plugin_neko_id_card`，不要自动加 README/License。
5. **推源码**（在插件目录里推，不是整个 N.E.K.O 仓库）：
   ```bash
   cd plugin/plugins/neko_id_card
   git add . && git commit -m "feat: first release"
   git remote add origin https://github.com/<你的账号>/n.e.k.o_plugin_neko_id_card.git
   git push -u origin main
   ```
6. **等 Actions 的 Verify N.E.K.O Plugin 通过**。
7. **投稿审核**：打开 https://market.project-neko.cn/#/upload ，填仓库地址 → 读取信息 → 选分区/标签 → 提交审核。
8. **审核通过后发版**：
   ```bash
   uv run neko-plugin publish neko_id_card
   ```
   它会打 GitHub Release、生成 `.neko-plugin` 并发布到 market 的 stable 渠道。

注意：插件 ID 发布后不能改；同一个版本号不能重复发布。

## 依赖

- Pillow
- 中文字体（优先鸿蒙黑体，找不到会退回系统字体）

## 文件

```
neko_id_card/
├── plugin.toml          插件清单
├── config.example.toml  运行配置模板
├── __init__.py          插件入口（SDK）
├── card.py              卡片渲染核心（可独立运行）
└── README.md
```
