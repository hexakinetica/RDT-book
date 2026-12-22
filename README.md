<p align="center">
  <img src="docs/banner.jpg" width="100%" alt="The RDT Book: how a robot controller works">
</p>

<p align="center">
  <a href="https://github.com/hexakinetica/RDT-book/blob/main/RDT_Book_lastest%20.pdf"><img src="docs/read.png" height="52" alt="Read the PDF"></a>
</p>

The RDT Book explains how to build the controller of an industrial robot: 345 pages, from the button on the screen to the servo motor. It is for engineers who can write code and want to know why a controller is built the way it is.

| Part | What it covers |
|---|---|
| I. Systems engineering | From a prototype to a product: requirements, the V-model and common mistakes |
| II. The language of a robot | Frames, kinematics and Jacobians |
| III. The controller | The real-time part and the rest, shared state, the hardware layer and safety |
| IV. In C++ | Design patterns, lock-free queues and RAII |
| V. What comes next | Path correction, force control and more inputs and outputs |

<p align="center">
  <img src="docs/pages.jpg" width="100%" alt="Three pages of the book: design mistakes, the command lifecycle and latency">
</p>

## The code behind it

The book explains [RDT-core](https://github.com/hexakinetica-labs/RDT-core), an open C++ controller you can build and run. Our current controller, [HexaMotion](https://github.com/hexakinetica/HexaMotion), grew out of it.

## Status

This is a public draft, version 0.69. Found a mistake or an unclear passage? Open an [issue](https://github.com/hexakinetica/RDT-book/issues) or write to [contact@hexakinetica.com](mailto:contact@hexakinetica.com).

## Cite and share

DOI [10.5281/zenodo.15866825](https://doi.org/10.5281/zenodo.15866825). The book is free to share and adapt under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), with credit.

To build the PDF from its LaTeX source, run `lualatex main.tex` twice.
