# 🐕 Dog Owners Data Analysis

A fun Python data analysis project visualizing dog owner statistics from Kaggle dataset (2015-2017).

_Vibed_ up ✨ very quickly as an example for how to use GitHub Copilot agentically in VSCode to explore an existing dataset using Python, and visualising insights with a basic webpage.  

Created at [Codebar Cambridge](https://codebar.io/cambridge) on 28/01/2026. 

## Features

- **Data Analysis**: Python script using pandas for analyzing dog ownership trends
- **Web Visualization**: Interactive charts showing trends and breed popularity using Chart.js
- **Clean Setup**: Virtual environment with proper dependency management

## Setup

1. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Add your Kaggle dataset CSV files to the project directory

4. Run the analysis:
```bash
python analyze_dogs.py
```

5. View the visualization:
```bash
python3 -m http.server 8000
```
Then open `localhost:8000` in your browser

## Dataset

This project uses dog owner data from Zurich. Place the following CSV files in the project directory:
- `20151001hundehalter.csv`
- `20160307hundehalter.csv`
- `20170308hundehalter.csv`
- `zuordnungstabellehunderassehundetyp.csv`

The dataset can be found on Kaggle: 
[kaggle.com/datasets/kmader/dogs-of-zurich](https://www.kaggle.com/datasets/kmader/dogs-of-zurich)

You will need to download the `.zip` file to access the `.csv` files. 

## Technologies

- Python 3.12
- pandas for data analysis
- Chart.js for visualization
- Vanilla HTML/CSS/JavaScript
