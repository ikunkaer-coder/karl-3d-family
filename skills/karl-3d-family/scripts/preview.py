"""Build a local shot review page. Only the media path and cue notes are embedded."""
import argparse
import html
import json
import math
import os
from pathlib import Path
from urllib.parse import quote


def load_cues(path):
    rows = json.loads(path.read_text(encoding="utf-8-sig")) if path else [[0, "全片", ""]]
    if not isinstance(rows, list) or not rows:
        raise ValueError("需要至少一个镜头")
    previous = -1
    for index, row in enumerate(rows):
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError(f"第 {index+1} 项需要起始秒、动作、声音")
        t, action, sound = row
        if (type(t) not in (int, float) or not math.isfinite(t)
                or t <= previous or (index == 0 and t != 0)):
            raise ValueError("时间必须从 0 开始并严格递增")
        if not isinstance(action, str) or not action.strip() or not isinstance(sound, str):
            raise ValueError("动作和声音需为文本，动作不能为空")
        previous = t
    return rows


PAGE = """<!doctype html><html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#f8f3e6;color:#161c28;font:16px system-ui,sans-serif}}
main{{width:min(900px,94vw);margin:4vh auto;display:grid;grid-template-columns:1fr 1fr;gap:5%;align-items:center}}
video{{background:#151822;display:block;width:100%;max-height:89vh;border:3px solid;border-radius:15px;box-shadow:5px 6px #151822}}
h1{{font-size:clamp(23px,3vw,36px);margin:12px 0 24px}}small,b{{font:bold 14px monospace;color:#214be0}}
button{{border:2px solid #161c28;border-radius:9px;background:white;width:100%;display:block;margin:11px 0;padding:12px;text-align:left;font:inherit;cursor:pointer}}
button[aria-current=true]{{background:#ffda45;box-shadow:3px 3px #161c28}}
span{{display:block;margin:5px 0 0;color:#434856;font-size:14px}}output{{display:block;font-size:14px;color:#a12e17}}
@media(max-width:640px){{main{{display:block;margin:12px auto}}video{{max-height:55vh;margin-bottom:22px}}}}
</style><main><video controls playsinline preload="metadata" src="{src}"></video>
<section><small>KARL / SHOT REVIEW</small><h1>{title}</h1><output role="status"></output>{buttons}</section></main>
<script>
const video=document.querySelector('video'),buttons=Array.from(document.querySelectorAll('button'));
const report=document.querySelector('output');
function check(){{
  if(video.error)report.textContent='无法播放。请检查相对路径及浏览器解码支持。';
  else if(video.duration)report.textContent=+buttons[buttons.length-1].dataset.t>=video.duration?'有分镜超出片长，请核对时间表。':'';
}}
function update(){{
  const t=video.currentTime;
  buttons.forEach((b,i)=>b.setAttribute('aria-current',String(t>=+b.dataset.t&&(!buttons[i+1]||t<+buttons[i+1].dataset.t))));
}}
buttons.forEach(b=>b.onclick=()=>{{
  if(+b.dataset.t>=video.duration)return;
  video.currentTime=+b.dataset.t;
  video.play().catch(()=>report.textContent='请点击视频中的播放按钮。');
}});
video.onloadedmetadata=video.onerror=check;
video.ontimeupdate=video.onseeked=update;
check();update();
</script></html>"""


def main():
    parser = argparse.ArgumentParser(description="卡尔说 · 本地分镜播放器")
    parser.add_argument("clip", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--cues", type=Path)
    parser.add_argument("--title", default="亲子短片 · 分镜预览")
    args = parser.parse_args()
    if not args.clip.is_file() or args.clip.suffix.lower() not in {".mp4", ".webm"}:
        parser.error("请选择现有的 MP4 或 WebM")
    if args.output.suffix.lower() != ".html":
        parser.error("输出文件需使用 .html 扩展名")
    try:
        rows = load_cues(args.cues)
        source = args.clip.resolve()
        try:
            relative = os.path.relpath(source, args.output.parent.resolve())
            src = quote(Path(relative).as_posix())
        except ValueError:  # Windows volumes cannot share a relative path.
            src = source.as_uri()
            print("跨盘预览使用本机绝对路径，请勿公开上传生成的 HTML。")
        buttons = "".join(
            f'<button data-t="{t}"><b>S{i:03d} · {t:.2f}s</b>　{html.escape(action)}'
            f'<span>{html.escape(sound)}</span></button>'
            for i, (t, action, sound) in enumerate(rows, 1))
        page = PAGE.format(title=html.escape(args.title), buttons=buttons,
                           src=src)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8") as out:
            out.write(page)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(args.output)


if __name__ == "__main__":
    main()
