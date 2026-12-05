import os
import tempfile

import matplotlib
matplotlib.use("Agg")  # draw charts without opening a window
import matplotlib.pyplot as plt
import pandas as pd
from fpdf import FPDF

def read_data(file_path):
    """Reads AI-related data from a CSV file into a Pandas DataFrame."""
    return pd.read_csv(file_path)

def analyze_data(df):
    """Performs analysis on AI-related data."""
    return {
        'Total AI Topics': len(df),
        'Average Impact Score': df['Impact Score'].mean(),
        'Key Areas': df['Topic'].tolist(),
        'Descriptions': dict(zip(df['Topic'], df['Description'])),
        'Scores': dict(zip(df['Topic'], df['Impact Score']))
    }

def create_chart(scores, chart_file):
    """Saves a bar chart of impact scores as an image."""
    ordered = sorted(scores.items(), key=lambda item: item[1])
    plt.figure(figsize=(8, 4.5))
    plt.barh([topic for topic, _ in ordered], [score for _, score in ordered])
    plt.xlim(0, 10)
    plt.xlabel("Impact Score")
    plt.title("Impact Score by Topic")
    plt.tight_layout()
    plt.savefig(chart_file, dpi=150)
    plt.close()

def generate_pdf_report(summary, output_file):
    """Generates a PDF report on the Importance of AI using FPDF."""
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, "The Importance of AI", ln=True, align='C')
    pdf.ln(10)

    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, f"Total AI Topics Covered: {summary['Total AI Topics']}", ln=True)
    pdf.cell(200, 10, f"Average Impact Score: {summary['Average Impact Score']:.2f}", ln=True)
    pdf.ln(10)

    pdf.set_font("Arial", 'B', 14)
    pdf.cell(200, 10, "Key Areas Where AI is Important:", ln=True)
    pdf.set_font("Arial", size=12)
    
    for topic in summary['Key Areas']:
        pdf.cell(200, 10, f"- {topic}", ln=True)
    pdf.ln(10)

    pdf.set_font("Arial", 'B', 14)
    pdf.cell(200, 10, "Brief Descriptions:", ln=True)
    pdf.set_font("Arial", size=12)

    for topic, desc in summary['Descriptions'].items():
        pdf.multi_cell(0, 8, f"{topic}: {desc}")
        pdf.ln(3)

    chart_file = os.path.join(tempfile.gettempdir(), "impact_chart.png")
    create_chart(summary['Scores'], chart_file)
    pdf.add_page()
    pdf.image(chart_file, x=10, w=190)

    pdf.output(output_file)
    print(f"Report generated: {output_file}")

if __name__ == "__main__":
    file_path = "data.csv"  # Input CSV file with AI-related topics
    output_file = "AI_Report.pdf"  # Output PDF file
    
    try:
        df = read_data(file_path)
        summary = analyze_data(df)
        generate_pdf_report(summary, output_file)
    except FileNotFoundError:
        print("Error: data.csv not found. Please make sure the file exists in the same directory.")
    except Exception as e:
        print(f"An error occurred: {e}")
