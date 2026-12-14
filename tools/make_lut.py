#!/usr/bin/env python3
"""Build a .cube 3D LUT that moves a clip's colour toward a reference clip (Reinhard transfer in Lab).

Usage: make_lut.py REF_VIDEO SRC_VIDEO OUT.cube
Chroma (a, b) statistics come from the wall area (same background in both shots);
lightness is matched on the whole frame through percentiles so contrast follows the reference.
"""
import subprocess, sys
import numpy as np
from skimage import color

W, H = 270, 480
def frames(path, n=12):
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                               capture_output=True, text=True).stdout)
    out = []
    for k in range(n):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{dur * (k + .5) / n}", "-i", path, "-frames:v", "1",
                              "-vf", f"scale={W}:{H}", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"],
                             capture_output=True).stdout
        out.append(np.frombuffer(raw, np.uint8).reshape(H, W, 3) / 255.0)
    return np.stack(out)

ref, src = frames(sys.argv[1]), frames(sys.argv[2])
lab_r, lab_s = color.rgb2lab(ref), color.rgb2lab(src)
wall = (slice(None), slice(int(H * .04), int(H * .36)), slice(None))   # wall above the head

def stats(lab, region):
    x = lab[region].reshape(-1, 3)
    return x.mean(0), x.std(0)
mr, sr = stats(lab_r, wall); ms, ss = stats(lab_s, wall)
# lightness: percentile mapping over the whole frame
qs = np.linspace(1, 99, 25)
Lr = np.percentile(lab_r[..., 0], qs); Ls = np.percentile(lab_s[..., 0], qs)

N = 33
g = np.linspace(0, 1, N)
b_, g_, r_ = np.meshgrid(g, g, g, indexing="ij")          # .cube: red changes fastest
rgb = np.stack([r_, g_, b_], -1).reshape(-1, 1, 3)
lab = color.rgb2lab(rgb)
L = np.interp(lab[..., 0], Ls, Lr)
a = (lab[..., 1] - ms[1]) * (sr[1] / ss[1]) + mr[1]
b = (lab[..., 2] - ms[2]) * (sr[2] / ss[2]) + mr[2]
# keep neutral greys (skin / jacket) from being pushed too far: blend chroma shift by saturation
chroma = np.hypot(lab[..., 1], lab[..., 2])
w = np.clip(chroma / 25, 0.75, 1.0)
a = lab[..., 1] + (a - lab[..., 1]) * w
b = lab[..., 2] + (b - lab[..., 2]) * w
out = np.clip(color.lab2rgb(np.stack([L, a, b], -1)), 0, 1).reshape(-1, 3)
with open(sys.argv[3], "w") as f:
    f.write(f"LUT_3D_SIZE {N}\n")
    for r, gg, bb in out:
        f.write(f"{r:.6f} {gg:.6f} {bb:.6f}\n")
print("ref wall Lab", mr.round(1), "src wall Lab", ms.round(1), "L ref", Lr[[0, 12, 24]].round(1), "L src", Ls[[0, 12, 24]].round(1))
