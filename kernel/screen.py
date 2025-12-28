import base64

import mss
import mss.tools


def capture_fullscreen_png_bytes():
    with mss.mss() as sct:
        monitor = sct.monitors[0]
        grab = sct.grab(monitor)
        return mss.tools.to_png(grab.rgb, grab.size)


def capture_fullscreen_base64():
    png_bytes = capture_fullscreen_png_bytes()
    return base64.b64encode(png_bytes).decode("ascii")
