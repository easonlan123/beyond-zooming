"""Split the RL curves into two panels and save the photo figures as JPEG at print resolution."""
import os

from PIL import Image

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")
curves = Image.open(os.path.join(FIG, "rl_curves.png")).convert("RGB")
curves.crop((0, 0, 752, curves.height)).save(os.path.join(FIG, "rl_curves_a.png"))
curves.crop((752, 0, 1504, curves.height)).save(os.path.join(FIG, "rl_curves_b.png"))
for name in ["paper_problem", "paper_qual_degradations", "paper_zoom", "paper_pipeline", "paper_qual_main",
             "paper_qual_main2", "gpt_cases"]:
    im = Image.open(os.path.join(FIG, name + ".png")).convert("RGB")
    im.thumbnail((1950, 1950))
    im.save(os.path.join(FIG, name + ".jpg"), quality=92, subsampling=0)
