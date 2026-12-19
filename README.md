# wander-profile

Extracts a continuous pixel gradient from a random walk across an image.

## Overview

`wander-profile` generates or loads a static color image, plots a random walk starting from the center coordinates, extracts the exact pixel sequence along the path, and stretches those pixels horizontally into a continuous color gradient profile.

Designed to run completely headlessly, it saves all steps as PNG artifacts.

## Installation

```bash
pip install -r requirements.txt
```

## Running

Execute the main script:

```bash
python main.py
```

This will produce three output files in the local directory:
1. `input_image.png` - The source synthetic color gradient image.
2. `walk_visualization.png` - The source image overlaid with the path of the random walk and its center start point.
3. `gradient_profile.png` - The final horizontally-stretched continuous color gradient profile derived from the sampled path.