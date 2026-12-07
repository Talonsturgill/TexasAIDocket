"""Responsive article images derived from shipped artwork without rewriting that artwork.

The source files are often twice the displayed dimensions. Each build publishes smaller
derivatives and keeps a content-addressed scratch cache so reproducibility checks do not
repeat every encode. A cache miss always has the same committed source and encoder settings.
"""
from __future__ import annotations

import hashlib
import html
import io
import math
from pathlib import Path

from PIL import Image, ImageChops, ImageStat, __version__ as PILLOW_VERSION, features

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / "out" / "article-media" / "tmp"
WIDTHS = (540, 1080)
COVER_WIDTHS = (320, 640, 1080)
# THE LADDER RUNS DOWN, AND IT STOPS AT A BYTE BUDGET RATHER THAN A PSNR FLOOR.
#
# It used to run up from q82 until the decode cleared 40 dB against the resized source, and fall
# back to LOSSLESS when nothing did. The film grain every slide carries is noise by design, noise
# is exactly what a lossy encoder spends its loss on, and no quality on that ladder ever reached
# 40 dB: every slide fell through to lossless at about a megabyte per 1080 wide image, fifteen
# megabytes for one article (measured December 6th, 2026). PSNR against grain says nothing about
# what a reader sees either. The heaviest grained slide on the site scores 25.9 dB at q82 and 26.5
# at q96 while tripling in size.
#
# So the first quality whose encode fits the budget ships, and the floor is q70, where type on a
# slide stays clean. A typical 1080 slide lands near 100 to 160 KB at q82 or q76 (median 90 KB,
# ninetieth percentile 155 KB across the 860 built on December 7th, 2026). The dozen heavily
# grained ones stop at q70, between 300 and 490 KB, still a third of what they were. Going lower
# does not help them: the heaviest is 491 KB at q70 and 385 KB at q40, because the grain is the
# cost, and only blurring it away gets under the budget, which softens the type.
QUALITY_LADDER = (82, 76, 70)
# The budget for a 1080 wide derivative, scaled by area for the narrower ones.
BUDGET_BYTES_1080 = 160_000
# The heaviest derivative a page may ship. `media_check.py` fails a build that publishes one
# over it, so a future encoder change cannot quietly put the megabyte images back. It sits above
# the heaviest grained slide at q70 and far below a lossless one.
MAX_DERIVATIVE_BYTES = 512_000
ENCODER = f"v2-budget{BUDGET_BYTES_1080}-pillow{PILLOW_VERSION}-webp{features.version('webp')}"


def psnr(source: Image.Image, result: Image.Image) -> float:
    rms = ImageStat.Stat(ImageChops.difference(source, result)).rms
    mse = sum(x * x for x in rms) / len(rms)
    return math.inf if mse == 0 else 20 * math.log10(255) - 10 * math.log10(mse)


def budget(width: int) -> int:
    """The byte budget for one derivative, by area against the 1080 wide budget."""
    return max(24_000, round(BUDGET_BYTES_1080 * (width / 1080) ** 2))


def encode(source: Path, width: int) -> bytes:
    """The highest quality on the ladder whose encode fits the width's byte budget.

    Dimensions never change here beyond the intended resize. When no rung fits, the last rung
    ships, which bounds the cost of a heavily grained slide without dropping below q70.
    """
    with Image.open(source) as opened:
        image = opened.convert("RGB")
        width = min(width, image.width)
        height = round(image.height * width / image.width)
        image = image.resize((width, height), Image.Resampling.LANCZOS)
        data = b""
        for quality in QUALITY_LADDER:
            stream = io.BytesIO()
            image.save(stream, "WEBP", quality=quality, method=6)
            data = stream.getvalue()
            if len(data) <= budget(width):
                return data
        return data


def cache_dir() -> Path:
    """Where encodes are kept between builds.

    ARTICLE_MEDIA_CACHE lets every checkout on one machine share a single cache. The guard
    suite builds the site from fresh clones and temporary copies, and each one used to start
    from an empty cache inside itself and re-encode every image, which made one guard run cost
    close to an hour. The key is the source bytes plus the encoder and width, so an entry is
    valid for any checkout that holds the same source, and sharing it cannot change an output.
    """
    import os
    override = os.environ.get("ARTICLE_MEDIA_CACHE")
    return Path(override) if override else CACHE


def _cache_path(raw: bytes, width: int) -> Path:
    key = hashlib.sha256(raw + f"{ENCODER}:{width}".encode()).hexdigest()
    return cache_dir() / f"{key}.webp"


def _store(cached: Path, data: bytes) -> None:
    cached.parent.mkdir(parents=True, exist_ok=True)
    # Separate build processes may share this cache. An atomic rename prevents readers
    # from treating a partially written image as a completed encode.
    import tempfile
    with tempfile.NamedTemporaryFile(dir=cached.parent, suffix=".webp", delete=False) as temp:
        temp.write(data)
        temp_path = Path(temp.name)
    temp_path.replace(cached)


def _encode_job(job: tuple[str, int]) -> tuple[str, int, bytes]:
    source, width = job
    return source, width, encode(Path(source), width)


def warm(jobs: list[tuple[Path, int]]) -> None:
    """Encode every missing derivative across the machine's cores before the build reads them.

    The encode is deterministic for a given source, width and encoder, so doing the misses in
    parallel ahead of time changes only the wall clock. A warm cache makes this a no-op.
    """
    import os
    missing = []
    for source, width in jobs:
        cached = _cache_path(source.read_bytes(), width)
        if not cached.exists():
            missing.append((str(source), width, cached))
    if not missing:
        return
    workers = min(len(missing), os.cpu_count() or 1)
    if workers < 2:
        for source, width, cached in missing:
            _store(cached, encode(Path(source), width))
        return
    from concurrent.futures import ProcessPoolExecutor
    where = {(source, width): cached for source, width, cached in missing}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for source, width, data in pool.map(_encode_job,
                                            [(m[0], m[1]) for m in missing], chunksize=4):
            _store(where[(source, width)], data)


def derivative(source: Path, width: int) -> tuple[bytes, int, int]:
    raw = source.read_bytes()
    cached = _cache_path(raw, width)
    if cached.exists():
        data = cached.read_bytes()
    else:
        data = encode(source, width)
        _store(cached, data)
    # The dimensions are in the WebP header. Decoding every pixel to read them was about a
    # tenth of a warm build, and the header and the decoded frame always agree on size.
    with Image.open(io.BytesIO(data)) as image:
        return data, image.width, image.height


def prepare(runs: list, out: Path) -> None:
    """Write the public derivatives before any page refers to them."""
    jobs = []
    for run in runs:
        for name in run["files"]:
            source = ROOT / "runs" / "carousel" / run["date"] / name
            widths = sorted(set(WIDTHS + (COVER_WIDTHS if name == run["cover"] else ())))
            jobs.extend((source, width) for width in widths)
    warm(jobs)
    for run in runs:
        run["media"] = {}
        for name in run["files"]:
            source = ROOT / "runs" / "carousel" / run["date"] / name
            widths = sorted(set(WIDTHS + (COVER_WIDTHS if name == run["cover"] else ())))
            variants = []
            for width in widths:
                data, actual_width, height = derivative(source, width)
                digest = hashlib.sha256(data).hexdigest()[:12]
                rel = (Path("media/articles") / run["date"] /
                       f"{source.stem}-{actual_width}-{digest}.webp")
                dest = out / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data)
                variants.append({"src": rel.as_posix(), "width": actual_width,
                                 "height": height, "bytes": len(data)})
            run["media"][name] = variants


def image_attrs(run: dict, name: str, depth: int, *, cover: bool = False,
                lazy: bool = True) -> str:
    """The same responsive selection for article cards and full slides."""
    variants = run.get("media", {}).get(name, [])
    if not variants:
        # Standalone renderer fixtures do not run the asset build. The original is still a
        # real image, and a full build always prepares the derivatives first.
        url = ("https://raw.githubusercontent.com/Talonsturgill/TexasAIDocket/main/"
               f"runs/carousel/{run['date']}/{name}")
        return f'src="{html.escape(url, quote=True)}" width="1080" height="1350"'
    wanted = COVER_WIDTHS if cover else WIDTHS
    variants = [v for v in variants if v["width"] in wanted]
    chosen = variants[-1]
    prefix = "../" * depth
    srcset = ", ".join(f"{prefix}{v['src']} {v['width']}w" for v in variants)
    sizes = ("(max-width: 640px) calc(100vw - 48px), (max-width: 980px) 45vw, 360px"
             if cover else "(max-width: 1128px) calc(100vw - 48px), 1080px")
    # Most callers lazy-load these images. Let supporting browsers use the actual grid cell
    # width; retain explicit fallback sizes for older engines. The dimensions reserve space.
    # sizes="auto" is valid only on a lazy image, so an eager one keeps the explicit list.
    auto = "auto, " if lazy else ""
    return (f'src="{prefix}{chosen["src"]}" srcset="{srcset}" sizes="{auto}{sizes}" '
            f'width="{chosen["width"]}" height="{chosen["height"]}" decoding="async"')
