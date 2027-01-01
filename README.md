# BioStats Lab

**A Python-based biomarker data analysis and data-quality pipeline.**

## About the Project

BioStats Lab is an evolving data analytics project built to explore, analyse, and validate hypothetical biomarker datasets using Python.

The project currently focuses on generating synthetic biomarker data, performing basic statistical analysis, introducing data-quality issues, and identifying inconsistencies through automated checks.

It is being developed as a learning-oriented project with the long-term goal of evolving into a more comprehensive and reproducible biomedical data analysis platform.

## Current Features

### 1. Synthetic Data Generation

- Generates hypothetical biomarker measurements.
- Creates sample IDs and associated metadata.
- Uses NumPy for numerical data generation.
- Stores generated datasets in CSV format.

### 2. Statistical Analysis

- Loads biomarker datasets using Pandas.
- Calculates descriptive statistical measures.
- Explores the distribution and characteristics of biomarker measurements.

### 3. Raw Data Generation

Introduces controlled data-quality issues into the synthetic dataset, including:

- Randomly missing biomarker values.
- Duplicate records.
- Invalid age values.
- Negative biomarker measurements.
- Conflicting biomarker measurements associated with the same Sample ID.

### 4. Data Quality Inspection

Automatically checks for:

- Missing values in individual columns.
- Completely duplicated records.
- Repeated Sample IDs.
- Invalid age values.
- Negative biomarker measurements.
- Multiple unique biomarker measurements associated with the same Sample ID.
- Dataset dimensions, column names, and data types.

## Dataset Information

The synthetic dataset currently contains the following fields:

| Column              | Description                     |
| ------------------- | ------------------------------- |
| Sample_ID           | Unique sample identifier        |
| IL-1B_Concentration | Hypothetical IL-1β measurement  |
| AMMP8_Concentration | Hypothetical aMMP-8 measurement |
| MIP1A_Concentration | Hypothetical MIP-1α measurement |
| Age                 | Hypothetical sample age         |
| Collection_Date     | Sample collection date          |

**Note:** All data generated so far is hypothetical and intended for programming and analytical practice. It is not clinical data and must not be used for medical diagnosis or clinical conclusions.

## Project Structure

```text
biostats-lab/
│
├── src/
│   ├── generate_data.py
│   ├── generate_raw_data.py
│   ├── analysis.py
│   └── data_quality_check.py
│
├── hypothetical_biomarker_data.csv
├── hypothetical_biomarker_raw_data.csv
├── requirements.txt
├── .gitignore
└── README.md
```

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/manya1bhatia/BioStats-Lab
cd biostats-lab
```

Replace `https://github.com/manya1bhatia/BioStats-Lab` with your actual repository URL.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

For Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the project scripts

Run the scripts from the project root directory:

```bash
python src/generate_data.py
python src/analysis.py
python src/generate_raw_data.py
python src/data_quality_check.py
```

The data-generation scripts create the corresponding CSV files in the project root.

## Current Development Status

- [x] Synthetic biomarker dataset generation
- [x] Basic statistical analysis
- [x] Introduction of controlled data-quality issues
- [x] Automated data-quality inspection
- [ ] Data validation and issue flagging
- [ ] Data cleaning and preprocessing
- [ ] Exploratory data analysis and visualization
- [ ] Advanced statistical analysis

## Future Goals

BioStats Lab will progressively evolve to include:

- Reproducible data-processing workflows.
- Structured data validation and cleaning.
- Exploratory data analysis and visualization.
- Advanced statistical methods.
- Machine learning-based biomarker analysis where scientifically justified.
- Database integration and backend development.
- An interactive interface for dataset analysis.
- Testing, documentation, and deployment.

---

**Project Status:** Under active development.

**Purpose:** Learning, experimentation, and development of reliable biomedical data analytics workflows.
