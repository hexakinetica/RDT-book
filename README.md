<p align="center">
  <img src="docs/banner.jpg" width="100%" alt="The RDT Book: how a robot controller works">
</p>

<p align="center">
  <a href="https://github.com/hexakinetica-labs/RDT-book/blob/main/RDT-book.pdf"><img src="docs/read.png" height="52" alt="Read the PDF"></a>
</p>

The RDT Book explains how to build the controller of an industrial robot: 163 pages, from the button on the screen to the servo motor. It is for engineers who can write code and want to know why a controller is built the way it is. One move, 500 mm in a straight line, runs through the whole book and is worked out with real numbers.

| Part | What it covers |
|---|---|
| I. Systems engineering | From a prototype to a product: requirements, the V-model and common mistakes |
| II. The language of a robot | Frames, kinematics, speed, accuracy and calibration |
| III. The controller | Real time, the path of a command, drives and EtherCAT, faults and safety |
| IV. In C++ | The design as code, a complete real-time loop, tests and an honest simulator |
| V. What comes next | Following a seam, controlling force and a small robot language |

<p align="center">
  <img src="docs/pages.jpg" width="100%" alt="Three pages of the book: the frames of a robot cell, the first 300 milliseconds of a move and the lock-free queue">
</p>

## The code behind it

The book explains [RDT-core](https://github.com/hexakinetica-labs/RDT-core), an open C++ controller you can build and run. Our current controller, [HexaMotion](https://github.com/hexakinetica/HexaMotion), grew out of it.

## Status

The book was first published in 2025. This is the second edition, a public draft from December 2026. It is less than half as long as the first one and has more in it. Found a mistake or an unclear passage? Open an [issue](https://github.com/hexakinetica-labs/RDT-book/issues) or write to [contact@hexakinetica.com](mailto:contact@hexakinetica.com).

## Cite and share

The book is free to share and adapt under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), with credit. To cite it:

> Hexakinetica Robotics, *The RDT Book: Building a Real-World Robot Control System*, second edition, 2026. DOI: [10.5281/zenodo.25635293](https://doi.org/10.5281/zenodo.25635293)

To build the PDF from its LaTeX source, run `latexmk -lualatex -shell-escape main.tex`. The figures are drawn by `python _figures/src/draw.py`.
