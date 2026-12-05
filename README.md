# Automated Report Generation

Reads a CSV file about AI application areas and produces a formatted PDF report.

## Features

- Loads topics, descriptions and impact scores from `data.csv`
- Calculates the number of topics and the average impact score
- Writes a PDF listing the key areas and their descriptions

## Technologies

Python 3, Pandas, FPDF

## Input format

| Column | Meaning |
|---|---|
| `Topic` | Application area |
| `Description` | One-line explanation |
| `Impact Score` | Numeric score |

## How to run

```bash
git clone https://github.com/jukantiabhilash10/AUTOMATED-REPORT-GENERATION.git
cd AUTOMATED-REPORT-GENERATION
pip install -r requirements.txt
python report_generator.py
```

## Output

[AI_Report.pdf](AI_Report.pdf). After saving, the script also tries to open the file in VS Code if the `code` command is available.

## Internship details

Built during a Python Programming internship at **CODTECH IT Solutions** (10 February to 10 March 2025).

- Intern: Jukanti Abhilash (ID: CT08RXS)
- Mentor: Neela Santhosh
