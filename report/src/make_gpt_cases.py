"""Figure of two GPT-6.3 cases. Usage: python make_gpt_cases.py <gpt6.3/images folder> <output.png>"""
import glob
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

RED, GREEN = "#c01f3a", "#1d7a33"
plt.rcParams.update({"font.family": ["Liberation Sans", "DejaVu Sans"], "font.size": 7})
W, GAP = 3.25, 0.05
fig = plt.figure(figsize=(W, 4.1))


def load(q, pat):
    return Image.open(glob.glob(os.path.join(sys.argv[1], q, pat))[0]).convert("RGB")


def row(top, height, panels):
    """Images of one height side by side, with the label under each. `top` is in inches from the upper edge."""
    widths = [height * im.width / im.height for im, _, _ in panels]
    x, axes = (W - sum(widths) - GAP * (len(panels) - 1)) / 2, []
    for (im, label, color), w in zip(panels, widths):
        ax = fig.add_axes([x / W, 1 - (top + height) / 4.1, w / W, height / 4.1])
        ax.imshow(im, aspect="auto")
        ax.set_axis_off()
        ax.text(0.5, -0.04 / height, label, transform=ax.transAxes, ha="center", va="top", color=color)
        x += w + GAP
        axes.append(ax)
    return axes


def title(top, text):
    fig.text(0.5, 1 - top / 4.1, text, ha="center", va="top", style="italic", fontsize=7.5)


enhanced = load("Q61*", "02_提亮*")
title(0.02, "(a) Is the phone booth left or right of the yellow van?")
row(0.18, 0.78, [(load("Q61*", "01_Sev3輸入.png"), "Input (low light)", "black"),
                 (enhanced.crop((22, 0, enhanced.width - 4, enhanced.height)), "Brighten + contrast", "black"),
                 (load("Q61*", "03_*"), "Zoom: right ✓", GREEN)])
title(1.24, "(b) Is the trash can left or right of the stroller?")
row(1.40, 0.66, [(load("Q20*", "04_R2*"), "Round 2, deblur a crop: left ✗", RED),
                 (load("Q20*", "06_R3*"), "Round 3, deblur the image: right ✓", GREEN)])
zoom = load("Q20*", "08_R4*")
ax, = row(2.27, 1.33, [(zoom, "Round 4, zoom: right ✓", GREEN)])
k = zoom.width / 1400
for x, y, w, h, name in [(285, 325, 65, 85, "stroller"), (1148, 308, 82, 125, "trash can")]:
    ax.add_patch(plt.Rectangle((x * k, y * k), w * k, h * k, fill=False, ec="#ffd400", lw=1.4))
    ax.text((x + w / 2) * k, (y + h + 12) * k, name, ha="center", va="top", color="black", fontsize=6.5,
            bbox=dict(fc="#ffd400", ec="none", pad=1))
fig.savefig(sys.argv[2], dpi=400, bbox_inches="tight", pad_inches=0.02)
