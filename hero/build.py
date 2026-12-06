"""Build the itasca-mcp README hero GIF (assets branch: itasca-mcp.gif).

Six scenes, 2 s each, 720x331 at 10 fps. Every scene is a crop of a demo
recording with the prompt as a caption and the engine as a badge.

The three PFC scenes are taken frame-for-frame from the previous GIF (commit
5ec3108 of this branch: triaxial, Brazilian, flexible biaxial, hydraulic
fracture, washing machine). The FLAC3D and 3DEC scenes are cut here from the
raw screen recordings of three demo episodes (pit excavation, reinforced soil
wall, coal seam extraction). The recordings are not in the repository: point
ITASCA_MCP_DEMO at the folder that holds them (default ~/itasca-mcp-demo).

  python3 build.py            # -> out/itasca-mcp.gif (+ out/sheet.png to check it)

Needs ffmpeg-full (libass) in ~/.local/bin and gifsicle.
"""

import os
import subprocess
from pathlib import Path

HERE = Path(__file__).parent
DEMO = Path(os.environ.get("ITASCA_MCP_DEMO", Path.home() / "itasca-mcp-demo"))
FFMPEG = str(Path.home() / ".local/bin/ffmpeg-full")
W, H, FPS, N = 720, 331, 10, 20  # N frames per scene

PREV_COMMIT = "5ec3108"  # the GIF the PFC scenes come from

# Scenes cut here. "times" are source seconds, one per output frame.
# "crop" is w:h:x:y on the 1920x1080 recording, at the GIF's 720:331 aspect.
NEW = {
    # Nothing animates in this recording: the plot jumps from one construction
    # stage to the next, so the scene is six of them in order: soil block, piles,
    # crown beam and first struts, 2 m excavated, waler and second struts, 6 m
    # excavated. 442-445 s is a transient deformed view and is avoided; the crop
    # stops above the Codex widget at the bottom of the plot pane.
    "pit": {
        "src": DEMO / "13-pit-excavation/pit-excavation.mp4",
        "crop": "1760:809:160:42",
        "times": [120] * 3 + [243] * 3 + [290] * 3 + [470] * 4 + [512] * 3 + [600] * 4,
        "caption": "Excavate a braced foundation pit",
        "engine": "FLAC3D",
    },
    # The first build, in the group-coloured overview plot: ten lifts with
    # their geogrids, then the ties and anchor plates. The displacement plots
    # of this episode are drawn at a deformation factor of 10 and are left out.
    "fill": {
        "src": DEMO / "14-retaining-wall/2026-11-28 18-25-08.mp4",
        "crop": "1620:745:300:45",
        "times": [405.2 + 0.9 * i for i in range(17)] + [426.0] * 3,
        "caption": "Build a reinforced soil wall",
        "engine": "FLAC3D",
    },
    # First extraction run in the Strata plot. 483-499 s is skipped (the user
    # is on the uncoloured displacement plot); none of the times fall on the
    # black frames listed as DARK in 15-strata-excavation/build.py.
    "strata": {
        "src": DEMO / "15-strata-excavation/2026-12-01 23-15-17.mp4",
        "crop": "1340:616:580:100",
        "times": [456.5, 456.5, 459.5, 461.5, 463.0, 464.5, 465.5, 466.5, 467.5, 468.5,
                  470.0, 473.0, 477.0, 480.0, 482.0, 500.5, 503.5, 506.5, 509.5, 512.5],
        "caption": "Mine a coal seam step by step",
        "engine": "3DEC",
    },
}

# Final order: (scene, frame range in the previous GIF) or a NEW key. Engines alternate so
# the first six seconds already show PFC, FLAC and 3DEC.
ORDER = [("triaxial", "#0-19"), "pit", ("hydrofrac", "#60-79"), "strata",
         ("flexible", "#40-59"), "fill"]

ASS = """[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 331
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Arial,28.5,&Hffffff,&Hffffff,&H0,&H0,1,0,0,0,100,100,0,0,1,3,0,2,10,10,12,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:01:00.00,Cap,,0,0,0,,“{caption}”{{\\fs18.5}}   {engine}
"""


def run(*cmd, cwd=None):
    subprocess.run([str(c) for c in cmd], check=True, cwd=cwd)


def build_scene(name, cfg, out):
    work = out / name
    work.mkdir(parents=True, exist_ok=True)
    for old in work.glob("f*.png"):
        old.unlink()
    for i, t in enumerate(cfg["times"]):
        run(FFMPEG, "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", cfg["src"], "-frames:v", "1",
            "-vf", f"crop={cfg['crop']},scale={W}:{H}:flags=lanczos", work / f"f{i:02d}.png")
    (work / "cap.ass").write_text(ASS.format(caption=cfg["caption"], engine=cfg["engine"]),
                                  encoding="utf-8")
    gif = out / f"{name}.gif"
    # Relative paths: the ass filter's argument parser trips on ':' and spaces.
    run(FFMPEG, "-v", "error", "-y", "-framerate", FPS, "-i", "f%02d.png", "-filter_complex",
        "ass=cap.ass,split[a][b];[a]palettegen=max_colors=128[p];"
        "[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle",
        gif, cwd=work)
    return gif


def previous_gif(out):
    """The previous GIF: a local copy in prev/ if there is one, else from git."""
    local = HERE / "prev/itasca-mcp.gif"
    if local.exists():
        return local
    prev = out / "prev.gif"
    data = subprocess.run(["git", "show", f"{PREV_COMMIT}:itasca-mcp.gif"], check=True,
                          capture_output=True, cwd=HERE).stdout
    prev.write_bytes(data)
    return prev


def main():
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    prev = previous_gif(out)
    parts = []
    for item in ORDER:
        if isinstance(item, str):
            parts.append(build_scene(item, NEW[item], out))
        else:
            name, frames = item
            gif = out / f"{name}.gif"
            run("gifsicle", "-U", prev, frames, "-o", gif)
            parts.append(gif)
    final = out / "itasca-mcp.gif"
    run("gifsicle", "--merge", *parts, "--loopcount=0", "-O3", "-o", final)
    # Contact sheet: one frame every 0.4 s, one row per scene. fps=10 first, because
    # held frames are stored once with a longer delay.
    run(FFMPEG, "-v", "error", "-y", "-i", final, "-vf",
        f"fps={FPS},select='not(mod(n,4))',tile=5x{len(ORDER)}:padding=3", "-frames:v", "1",
        out / "sheet.png")
    print(final, f"{final.stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
