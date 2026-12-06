# Engineering Lab Tools

![Tests](https://github.com/sardorbek-qadamov/Engineering-Lab-Tools/actions/workflows/tests.yml/badge.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Python](https://img.shields.io/badge/Python-3.12-blue.svg)
![Version](https://img.shields.io/badge/Version-0.1.0-orange.svg)

## Overview

Engineering Lab Tools is an open-source Python toolkit designed for engineering education, laboratory measurements, scientific research, sensor calibration and additive manufacturing.

The project aims to make engineering calculations accessible to students, researchers, educators and laboratory specialists.

## Features

- Statistical analysis of laboratory measurements
- Sample standard deviation
- Type A measurement uncertainty
- Linear sensor calibration
- Regression and R-squared analysis
- Dimensional tolerance inspection
- 3D printing cost estimation
- CSV data processing
- JSON output
- Automated software testing

## Getting Started

Requirements: Python 3.12 (tested version).

No external Python libraries are required.

Clone the repository:

```bash
git clone https://github.com/sardorbek-qadamov/Engineering-Lab-Tools.git
cd Engineering-Lab-Tools
```

## Usage Examples

### Measurement Analysis

```bash
python -m englab summary examples/measurements.csv
```

### Sensor Calibration

```bash
python -m englab calibrate examples/calibration.csv
```

### Dimensional Inspection

```bash
python -m englab inspect examples/measurements.csv --nominal 10 --tolerance 0.05
```

### 3D Printing Cost

```bash
python -m englab print-cost --grams 100 --price-per-kg 20 --hours 2 --watts 100 --electricity-price 0.5
```

## Software Testing

```bash
python -m unittest discover -s tests -v
```

The initial implementation passed all 11 automated unit tests using GitHub Actions.

## Scientific and Educational Applications

- Engineering laboratory education
- Experimental data processing
- Measurement uncertainty analysis
- Sensor calibration exercises
- Manufacturing quality control education
- Additive manufacturing cost analysis

## Limitations

This project is an early-stage educational toolkit. Example datasets are illustrative, not experimental research results. The software has not been independently validated or certified for industrial or safety-critical applications.

## Roadmap

- Graphical user interface
- Interactive scientific visualization
- Extended uncertainty analysis
- Excel report export
- Multilingual documentation
- Independent experimental validation

## Contributing

Researchers, students and developers are welcome to contribute meaningful improvements, independent validation, documentation and software tests.

See CONTRIBUTING.md for details.

## Project Maintainer

Sardorbek Qadamov

Tashkent, Uzbekistan

## License

Released under the MIT License.
