"""Press the visible start button by its accessibility bounds on a test emulator."""
import re
import subprocess
import xml.etree.ElementTree as ET

for item in ET.parse("menu.xml").iter("node"):
    if any("开始游戏" in item.get(key, "") for key in ("text", "content-desc")):
        x1, y1, x2, y2 = map(int, re.findall(r"\d+", item.attrib["bounds"]))
        subprocess.run(["adb", "shell", "input", "tap", str((x1+x2)//2), str((y1+y2)//2)], check=True)
        break
else:
    raise SystemExit("Start button missing from Android accessibility tree")
