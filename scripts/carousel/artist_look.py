#!/usr/bin/env python3
"""One slide artist's whole look at its own frame, in one call and one picture.

The December 16th deck spent $62 of its $165 on thirteen slide artists. The cover's artist made 119
model calls and read its own render 32 times, each call re-reading a context of 150,000 to 220,000
tokens. A look used to take five or six calls: render, read the PNG, make a 432 px copy, read that,
run qa, run value_register. This does all of it in one command and writes one picture, the full
frame beside its 432 px copy, so the artist reads one image per look and sees both sizes at once.
The artist sees exactly what it saw before; only the number of round trips changes.

    artist_look.py --slides-dir <dir> --render-dir <dir> --nn NN [--timeout 300000]
    artist_look.py --self-test

Prints the render result, the qa and value_register verdicts, the look count for this render dir,
and the path of `look-NN.png` to Read. Exit 0 when the frame rendered (gate refusals are printed for
the artist to fix), 1 when the render itself failed.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RENDER = ROOT / "scripts" / "carousel" / "render_one.py"  # the locked wrapper, so nine artists never race
QA = ROOT / ".claude" / "skills" / "carousel-engine" / "qa.py"
VALUE = ROOT / "scripts" / "carousel" / "value_register.py"
SMALL_W = 432
LOOK_W = 1080   # the full frame is shown at its design size; Read would shrink a 2160 px PNG anyway
GAP = 24


def compose(png: Path, out: Path) -> Path:
    from PIL import Image
    full = Image.open(png).convert("RGB")
    big = full.resize((LOOK_W, round(full.height * LOOK_W / full.width)), Image.LANCZOS)
    small = full.resize((SMALL_W, round(full.height * SMALL_W / full.width)), Image.LANCZOS)
    sheet = Image.new("RGB", (big.width + GAP + small.width, big.height), (128, 128, 128))
    sheet.paste(big, (0, 0))
    sheet.paste(small, (big.width + GAP, 0))
    sheet.save(out)
    return out


def tail(cmd: list[str], lines: int = 6) -> tuple[int, str]:
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    text = (p.stdout + p.stderr).strip().splitlines()
    return p.returncode, "\n".join("    " + t for t in text[-lines:])


def look(slides_dir: Path, render_dir: Path, nn: str, timeout: int) -> int:
    nn = f"{int(nn):02d}"
    render_dir.mkdir(parents=True, exist_ok=True)
    counter = render_dir / f".looks-{nn}"
    n = int(counter.read_text()) + 1 if counter.is_file() else 1
    counter.write_text(str(n))
    code, out = tail([sys.executable, str(RENDER), "--slides-dir", str(slides_dir), "--out-dir",
                      str(render_dir), "--only", nn, "--timeout", str(timeout)], 8)
    png = render_dir / f"slide-{nn}.png"
    print(f"render attempt {n} of this frame in {render_dir}: exit {code}\n{out}")
    if code != 0 or not png.is_file():
        print("artist_look: the render failed. Fix the error above and run this again.")
        return 1
    qa_code, qa_out = tail([sys.executable, str(QA), "--render-dir", str(render_dir)])
    vr_code, vr_out = tail([sys.executable, str(VALUE), "--render-dir", str(render_dir), "--look", "v2", "--probe"])
    print(f"qa: {'pass' if qa_code == 0 else 'REFUSED'}\n{qa_out}")
    print(f"value_register: {'pass' if vr_code == 0 else 'REFUSED'}\n{vr_out}")
    sheet = compose(png, render_dir / f"look-{nn}.png")
    print(f"READ THIS ONE IMAGE: {sheet} (the frame at 1080 px, and beside it the 432 px copy)")
    return 0


def self_test() -> int:
    from PIL import Image
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        Image.new("RGB", (2160, 2700), (200, 40, 90)).save(t / "slide-03.png")
        out = compose(t / "slide-03.png", t / "look-03.png")
        im = Image.open(out)
        good = im.size == (LOOK_W + GAP + SMALL_W, 1350) and im.getpixel((10, 10)) == (200, 40, 90) \
            and im.getpixel((LOOK_W + GAP + 10, 10)) == (200, 40, 90) and im.getpixel((LOOK_W + 5, 10)) == (128, 128, 128)
        print(("ok   " if good else "FAIL ") + "the look sheet holds the frame at 1080 px and its 432 px copy side by side")
        ok &= good
    print("artist_look self-test: " + ("all passed" if ok else "FAILED"))
    return 0 if ok else 1


def main() -> int:
    a = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    a.add_argument("--slides-dir", type=Path)
    a.add_argument("--render-dir", type=Path)
    a.add_argument("--nn")
    a.add_argument("--timeout", type=int, default=300000)
    a.add_argument("--self-test", action="store_true")
    args = a.parse_args()
    if args.self_test:
        return self_test()
    if not (args.slides_dir and args.render_dir and args.nn):
        a.error("--slides-dir, --render-dir and --nn are required")
    return look(args.slides_dir, args.render_dir, args.nn, args.timeout)


if __name__ == "__main__":
    sys.exit(main())
