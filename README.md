![卡尔说 · 3D 亲子短片](./docs/header.svg)

# karl-3d-family

把一个家庭小故事拆成能拍的镜头。用中文写清人物站位、动作、机位和音效，手里有视频时，还能生成一个本地审片页，点镜号就能跳到对应画面。

[看示例](skills/karl-3d-family/references/scarf.md) · [查看 Skill](skills/karl-3d-family/SKILL.md) · [卡尔说 @toolkaer](https://x.com/toolkaer)

## 先试一个故事

```text
$karl-3d-family 爸爸以为女儿又不肯戴围巾，其实她想分给爸爸一半。
做一支 8 秒竖屏 3D 动画，别用对白。先给我逐镜提示词和音效落点。
```

| 时间 | 画面 | 声音 |
| --- | --- | --- |
| 0–1.2 秒 | 女儿一把抓住围巾 | 棉袄摩擦，音乐突然停住 |
| 1.2–2.6 秒 | 爸爸挑起眉，俯下身 | 一声吸气 |
| 2.6–4.8 秒 | 围巾另一端落在爸爸肩上 | 流苏落下时敲一下木琴 |
| 4.8–6.2 秒 | 爸爸低头看看，再抬眼 | 两个上行的钢琴音 |
| 6.2–8 秒 | 两人轻轻碰一下额头 | 留下孩子的笑声 |

Skill 负责创作流程，播放器负责查看已有视频。生成新的角色动画需要另接视频模型或动画工具。模型的可用性、效果和费用取决于你的环境。

<a id="install"></a>
## 安装到 Codex

把这句话发给 Codex 即可。

```text
请用 $skill-installer 安装 https://github.com/ikunkaer-coder/karl-3d-family/tree/main/skills/karl-3d-family
```

也可以下载仓库，将 [skills/karl-3d-family](skills/karl-3d-family) 整个文件夹复制到 `~/.codex/skills/`。在新对话里输入 `$karl-3d-family` 调用。

## 已经有视频了？

在仓库根目录运行下面的命令。使用 Python 3.9 或更高版本，无需第三方库。把 `clip.mp4` 换成你自己的视频路径。

```sh
python skills/karl-3d-family/scripts/preview.py clip.mp4 review.html --title "围巾的另一头" --cues skills/karl-3d-family/references/scarf.json
```

打开 `review.html`，点击 S003 会跳到 2.6 秒。换故事时，复制 [示例时间表](skills/karl-3d-family/references/scarf.json)，每行依次填起始秒、动作、声音，从 0 开始递增。省略 `--cues` 可预览整片。

预览页直接读取本地 MP4 或 WebM，不上传、不转码，视频编码需受浏览器支持。跨盘时页面会包含本机文件地址，请留在本地。再次生成请用新文件名。

## 来源

由 [卡尔说](https://github.com/ikunkaer-coder) 编写。创作方向受 `linusscales-3d-family` 启发。本仓库独立编写了中文工作流、围巾案例与审片工具，未打包原技能或参考影片。
