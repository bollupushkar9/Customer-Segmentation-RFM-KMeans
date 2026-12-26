from pathlib import Path
import matplotlib.pyplot as plt
def save_current(path): Path(path).parent.mkdir(parents=True,exist_ok=True); plt.tight_layout(); plt.savefig(path,bbox_inches="tight"); plt.close()
