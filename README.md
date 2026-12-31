# deskthru.github.io

The website of [Deskthru](https://github.com/deskthru/deskthru), at <https://deskthru.github.io>.

The words are in `pages/`. After changing them, run `python3 build.py`, which writes the pages at the top level, and commit both.

The pictures in `assets/shots/` show the real iPhone app and the real windows of the Mac app. The Mac's desktop in them is drawn in `shots/desktop.html`, and its people and numbers are made up. No picture may ever show a real desktop, a real person's name, or a real pairing code. To take them again:

1. Here, draw the desktop. It is 1125 x 603 points, the shape an iPhone 18 Pro asks the Mac for:
   `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=2 --window-size=1125,603 --screenshot=shots/desktop.png "file://$PWD/shots/desktop.html"`
2. In Deskthru's own repository, `tools/site-shots.py <this folder>/shots/desktop.png <folder>` takes the iPhone's pictures in the simulator, and `DT_SNAPSHOTS=<folder> swift test --filter SnapshotTests` in `apps/host-mac` draws the Mac app's windows.
3. Here, `python3 shots.py <folder>`, then the picture for shared links with the command of step 1, `--force-device-scale-factor=1 --window-size=1200,630`, `assets/share.png` and `shots/share.html`, then `python3 build.py`.

The font is [Outfit](https://github.com/Outfitio/Outfit-Fonts), under the SIL Open Font License in `assets/outfit-LICENSE.txt`.
