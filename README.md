# Life K-Line Video (人生 K 线生成器 / Agent Skill)

> 一行命令或一句话，把任意历史人物的一生变成 **9:16 竖屏、毫秒级卡拍、暖纸极简质感** 的《人生 K 线》短视频。
> Turn any historical figure's biography into a beat-synced, museum-minimalist 9:16 "Life K-Line" MP4 video via pure Python (`Pillow` + `NumPy` + `FFmpeg`) or directly as an AI Agent Skill (Claude Code / Cursor / Codex / Gemini).

<p align="center">
  <img src="lishimin_climax.png" width="230" alt="李世民 登基涨停" />
  <img src="qinshihuang_legacy.png" width="230" alt="秦始皇 大一统余韵" />
</p>

## 核心特性 / Features

- **100% 程序化渲染，中文字体零乱码**：摒弃文生视频糊字问题，内置 Linux / macOS / Windows 跨平台中文字体自动探测。
- **真实音频瞬态卡拍（Onset Beat-Sync）**：通过低频重鼓（35–180Hz）与中高频打击乐（220–3600Hz）能量上升沿检测，将 121 根 K 线精准吸附到鼓点，高潮自动变速拉升（缺少 SciPy 时自动降级纯 NumPy 运行）。
- **完整支持公元前 & 公元后年份**：负数年份（如 `-259`）自动格式化为 `前259年`，跨公元折算身后年数自动跳过公元 0 年。
- **JSON 驱动，30 秒换人**：内置 **李世民**、**朱元璋**、**秦始皇** 3 套完整史实剧本，换人物只需改一份 JSON。
- **Agent Skill**：从源码生成可安装的 `life-kline-video` 目录，可导入兼容 Agent Skills 的工具。

## 快速开始 / Quick Start

在仓库根目录运行。需要 Python 3.8+、可从 PATH 调用的 [FFmpeg](https://ffmpeg.org/) 和中文字体。

```bash
python -m pip install -r requirements.txt
python render_kline.py --config zhuyuanzhang.json --audio bgm.aac --validate-only
python render_kline.py --config zhuyuanzhang.json --audio bgm.aac --out output/朱元璋_人生K线.mp4 --previews output/previews_zyz
```

将 `--config` 换为 `qinshihuang.json` 或 `lishimin.json` 可渲染其他内置样例。写新人物时，可以复制 [人物模板](examples/character-template.json) 并查阅 [配置参考](references/config.md)。

## 作为 AI Agent Skill 使用

```bash
python package_skill.py
```

将生成的 `output/skills/life-kline-video/` 整个目录复制到所用 Agent 的 Skill 目录。打包命令也支持 `--out` 指定其他输出父目录。该包包含 Skill 说明、渲染脚本、配乐、依赖和示例。

> 用 life-kline-video 技能，帮我做一个苏轼的人生 K 线视频。

默认模板围绕 116.1 秒内置配乐编排已故人物的生平。自选配乐需要覆盖视频时长，换曲后请重新核对高潮时点。使用 `--previews` 可导出 8 张默认验收帧，覆盖高潮、结局、引诗和尾卡。 [Skill 验收流程](SKILL.md)

## 参数说明 / CLI Options

| 参数 | 说明 | 默认值 |
| :--- | :--- | :--- |
| `--config` | 人物剧本 JSON 路径（必填） | — |
| `--audio` | 配乐路径，支持 `.aac`、`.mp3`、`.wav` 和 Base64 `.txt`/`.b64` | 无声渲染 |
| `--out` | 输出 MP4 路径，渲染时必填 | — |
| `--validate-only` | 校验人物配置和输入，跳过渲染 | 关闭 |
| `--previews` | 关键帧 PNG 输出目录 | 不导出 |
| `--crf` | H.264 画质系数，值越小画质越高 | `24` |
| `--font-serif` / `--font-sans` | 手动指定中文字体路径（默认自动探测） | 自动 |

## License

MIT License — 欢迎 Fork、二次创作与提交更多历史人物 JSON PR！
