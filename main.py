#!/usr/bin/env python3
"""Entry for make.fun bounty u-witty-gecko-78-funniest-dead-phone-excuse-186a427d by @piratedyan-02. Writes fixed text to entry.txt."""
import os
TEXT = "My phone died at 40% right as the taxi app asked for the code — apparently it saw the destination was my ex's wedding and chose death."
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
if __name__ == "__main__":
    main()
