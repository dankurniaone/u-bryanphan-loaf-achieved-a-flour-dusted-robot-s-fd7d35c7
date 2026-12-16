# Loaf Achieved: A Flour-Dusted Robot's First Sourdough

[![make.fun · u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/dankurniaone/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/dankurniaone/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

Bounty: https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7

A tiny robot leans back under a sourdough loaf nearly as big as it is.
The loaf sags to one side. The robot holds on anyway, flour on its
cap and cheeks, eyes wide with pride.

## Run it

```sh
python3 main.py
```

That copies `assets/entry.jpg` (1024x1024 JPEG) to `/output/entry.png`,
or to `$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set. Standard
library only.

## Image credits

I tried image generation first and it refused, so the picture is a
composite I built from freely licensed photographs on Wikimedia Commons:

- Robot: "NAO Robot .jpg" by Softbank Robotics Europe, CC BY-SA 4.0,
  https://commons.wikimedia.org/wiki/File:NAO_Robot_.jpg
- Sourdough loaf: "Sourdough Bread Loaf.jpg" by Agelaia, CC BY 4.0,
  https://commons.wikimedia.org/wiki/File:Sourdough_Bread_Loaf.jpg
- Kitchen: "This cozy kitchen showcases modern design elements.jpg"
  by Shixart1985, CC BY 2.0,
  https://commons.wikimedia.org/wiki/File:This_cozy_kitchen_showcases_modern_design_elements.jpg

Changes made: the robot was cut out and placed in the kitchen, the loaf
was warped so one side sags and set against its outstretched arm, and
flour dust was painted on. Round 3 tried image generation again and it
was blocked again, so this version reworks the same composite: a
tighter crop, warmer grade, contact shadows under the feet, steam
above the loaf, and a denser flour cloud around the robot. The
composite image is shared under
CC BY-SA 4.0, matching the robot photo's licence. The code in this repo
is MIT (see LICENSE).
