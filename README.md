# Python Calculator with Azure DevOps Integration

A simple Python calculator application with unit tests and Azure DevOps pipeline integration.

## Project Structure

```
.
├── calculator.py           # Main calculator module
├── test_calculator.py      # Unit tests
├── requirements.txt        # Python dependencies
├── azure-pipelines.yml     # Azure DevOps pipeline configuration
└── README.md              # This file
```

## Local Development

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# Run with JUnit XML output (Azure DevOps format)
pytest --doctest-modules --junitxml=junit/test-results.xml --cov=. --cov-report=xml
```

### View Coverage Report

After running tests with coverage, open `htmlcov/index.html` in your browser.

### Setting Up in Azure DevOps

1. Push this code to your Azure DevOps repository
2. Go to Pipelines > New Pipeline
3. Select your repository
4. Select "Existing Azure Pipelines YAML file"
5. Choose `azure-pipelines.yml`
6. Run the pipeline

The pipeline will automatically run on commits to `main` branches.
