# TinyTools Calculator

## How to run

### Install
pip install -r requirements.txt

### Lint
pylint --errors-only src
pytest --pylint src -v

### Tests
pytest tests -v

### Coverage
coverage run -m pytest tests
coverage report --fail-under=100


