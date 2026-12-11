"""Verify all 177+ location layouts render 4 distinct, valid camera angles: python -m tools.check_angles."""
import cairo
import numpy as np

from stickman import camera_cinema as CAM, locations as L
from stickman.core import surf_np


def check(mood="night"):
    total_views = 0
    for name in L.LAYOUTS:
        kit = L.angle_kit(name)
        assert len(kit) == 4 and kit[0] == "eye" and len(set(kit)) == 4, f"{name}: bad kit {kit}"
        loc = L.get(f"{name}_{mood}")
        hashes = set()
        for ang in kit:
            assert ang in CAM.ANGLES, f"{name}: unknown angle {ang}"
            surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 192, 80)
            c = cairo.Context(surf)
            loc.thumb(c, 192, 80, ss=.15, angle=ang)
            arr = surf_np(surf)[..., :3]
            assert arr.std() > 2.0, f"{name}#{ang}: blank/flat render (std={arr.std():.2f})"
            sig = bytes(arr[::8, ::8].mean(axis=2).astype(np.uint8).tobytes())
            assert sig not in hashes, f"{name}#{ang}: duplicate image inside 4-angle kit"
            hashes.add(sig)
            total_views += 1
        loc.free()
    print(f"{len(L.LAYOUTS)} layouts x 4 distinct real angles = {total_views} verified views OK.")


if __name__ == "__main__":
    check()
