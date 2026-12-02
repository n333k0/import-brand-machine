#!/bin/zsh
# Blank mockup photos for the Cositas Lindas Co. brand manual, made with Codex image generation
# (owner's ChatGPT account). The real logo is composited on top afterwards: the model never draws it.
cd "$(dirname "$0")"
gen() {
  codex exec --skip-git-repo-check -s workspace-write "Use your image generation tool to create ONE photorealistic studio photo, landscape 3:2: $2 Absolutely no text, no logo, no letters, no labels, no patterns anywhere. Save the resulting image file into the current directory as $1 (copy it from wherever the tool saves it). Reply only with the saved file path." > "log-$1.txt" 2>&1
}
gen box.png "a completely blank pastel sky-blue (#9FD3F0) corrugated cardboard mailer box, closed, seen exactly from above (top-down, flat lay, lid square to the camera), centred, on a flat even bubblegum pink (#EA7FA8) seamless background, soft warm daylight, short soft shadow, the lid is a large clean empty surface." &
gen tote.png "a completely blank cream (#FFF3E0) canvas tote bag hanging from a single small wooden peg on a flat even lilac (#C9B5F0) painted wall, perfectly front-facing, the bag hangs straight and flat with a large clean empty front surface, soft warm daylight." &
gen card.png "flat lay seen exactly from above: an open mint green gift box lined with soft pastel yellow tissue paper, with a completely blank cream square note card lying flat and square to the camera on top of the tissue, on a flat even violet (#7B4ECB) seamless background, soft warm daylight, short soft shadows." &
gen phone.png "a hand holding a modern smartphone upright, perfectly front-facing, screen facing the camera and fully visible, the screen is one flat solid pure green (#00FF00) colour edge to edge with no interface, on a flat even cream (#FFF3E0) seamless background, soft warm daylight." &
wait
ls -la *.png
