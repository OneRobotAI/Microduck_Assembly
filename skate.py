"""Build a local Microduck skate studio from the five supplied STL files."""
import base64
import json
from pathlib import Path
import sys
from urllib.request import urlopen
import webbrowser

NAMES = ("TPU滑轮", "右滑轮连接", "左滑轮连接", "右滑轮底板", "左滑轮底板")
SOURCE = "https://raw.githubusercontent.com/OneRobotAI/Microduck_Assembly/main/index.html"


def main():
    folder = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else Path.home() / "下载"
    files = {name: folder / (name + ".stl") for name in NAMES}
    missing = [str(p) for p in files.values() if not p.is_file()]
    if missing:
        raise SystemExit("缺少文件：\n" + "\n".join(missing))
    page = Path(__file__).with_name("index.html")
    if page.exists() and "skate-files" in page.read_text(encoding="utf-8"):
        html = page.read_text(encoding="utf-8")
    else:
        with urlopen(SOURCE, timeout=30) as response:
            html = response.read().decode("utf-8")
    if "skate-files" not in html or "<body" not in html and "<header" not in html:
        raise SystemExit("请获取第 44 版或更新的 index.html")
    models = {name: base64.b64encode(path.read_bytes()).decode("ascii")
              for name, path in files.items()}
    tag = '<script id="skate-files" type="application/json">' + json.dumps(models) + '</script>'
    output = Path.home() / ".local" / "share" / "microduck-skates" / "studio.html"
    output.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    output.write_text(html.replace("<header", tag + "<header", 1), encoding="utf-8")
    print("已生成本地轮滑版", output)
    webbrowser.open(output.as_uri() + "?foot=skateRight")


if __name__ == "__main__":
    main()
