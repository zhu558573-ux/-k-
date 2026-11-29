---
name: life-kline-video
description: 用人物生平生成卡拍的 9:16 人生 K 线 MP4。用户要求制作历史人物的人生 K 线、生平股价图或人物经历动画时使用。 Use for beat-synced historical biography charts and life stock-chart animations.
---

# Life K-Line Video

默认模板用约 116 秒的内置配乐讲述已故人物的生平，输出 720×1280、30 fps 的 MP4。高潮窗口和身后段落按这套配乐编排。自选配乐需要覆盖成片时长，换曲后应重新核对分镜和鼓点。

运行需要 Python 3.8+、中文字体，以及可从 PATH 调用且支持 libx264 的 FFmpeg。

1. 核对关键年份、事件和引诗出处。遇到有争议的时间或地点，用可证实的表述。把指数和高点标为叙事示意。
2. 复制 [人物模板](examples/character-template.json) 到工作目录，填写人物与分镜。字段、默认高潮窗口和示例在 [配置参考](references/config.md)。保留最终 JSON，便于复现和修改。
3. 先校验，再渲染。把命令中的 `<skill>` 替换为本文件所在目录。使用仓库克隆时，渲染脚本和配乐位于仓库根目录。

```bash
python -m pip install -r "<skill>/requirements.txt"
python "<skill>/scripts/render_kline.py" --config character.json --audio "<skill>/assets/bgm.aac" --validate-only
python "<skill>/scripts/render_kline.py" --config character.json --audio "<skill>/assets/bgm.aac" --out output/character.mp4 --previews output/previews
```

4. 检查导出的预览帧，重点看字幕、高潮印章、结局和引诗。用 FFmpeg 检查时长、画面尺寸和媒体轨，并完整解码。无声成片只检查视频轨。

```bash
ffmpeg -hide_banner -xerror -i output/character.mp4 -map 0:v:0 -map 0:a:0 -f null -
```

交付 MP4 和人物 JSON，并保留用于审阅的预览帧。使用默认模板时，成片应约 116 秒。
