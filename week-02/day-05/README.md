# Week 2 – Day 5: Automated Testing with pytest and GitHub Actions

## Project Overview

Built an automated testing and Continuous Integration (CI) workflow for a Python application deployment readiness checker.

The project demonstrates how automated tests can validate application configuration and how GitHub Actions can execute those tests whenever relevant code changes are pushed.

## Technologies

- Python 3.12
- pytest
- GitHub Actions
- Git and GitHub

## What I Built

- Refactored a Python deployment checker into a reusable validation function.
- Created automated tests using pytest.
- Tested valid production configurations.
- Tested production debug-mode errors.
- Tested invalid application ports.
- Tested warnings for single application replicas.
- Created a GitHub Actions CI workflow.

## Test Coverage

| Test | Expected Result |
|---|---|
| Valid production configuration | Pass |
| Debug enabled in production | Detect error |
| Invalid application port | Detect error |
| Single replica configuration | Generate warning |

## CI Pipeline

The GitHub Actions workflow:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs pytest.
4. Executes the automated tests.
5. Reports the test results.

## How to Run Locally

From the repository root:

```bash
python -m pip install pytest
cd week-02/day-05
python -m pytest tests/ -v
```

## DevOps Relevance

Automated testing helps detect application problems before deployment. Integrating pytest with GitHub Actions introduces continuous integration, allowing code changes to be validated automatically.

## Outcome

Successfully executed four automated tests through GitHub Actions. The CI workflow completed successfully.

## Future Improvements

- Add more test cases.
- Introduce test coverage reporting.
- Add code quality checks.
- Extend the pipeline to include deployment stages.