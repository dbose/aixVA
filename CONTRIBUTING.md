# Contributing to XVA Accelerator

Thank you for your interest in contributing to XVA Accelerator! This document provides guidelines and instructions for contributing.

## Code of Conduct

We are committed to providing a welcoming and inclusive environment for all contributors. Please be respectful and professional in all interactions.

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue on GitHub with:
- A clear, descriptive title
- Steps to reproduce the issue
- Expected vs actual behavior
- Your environment (OS, Python version, etc.)
- Any relevant code snippets or error messages

### Suggesting Enhancements

We welcome suggestions for new features or improvements! Please:
- Check if the feature has already been suggested
- Provide a clear description of the proposed feature
- Explain the use case and benefits
- Include examples if applicable

### Pull Requests

1. **Fork the repository** and create a new branch from `main`
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Write clear, concise commit messages
   - Follow the existing code style
   - Add tests for new functionality
   - Update documentation as needed

3. **Test your changes**
   ```bash
   pytest tests/
   ```

4. **Submit a pull request**
   - Provide a clear description of the changes
   - Reference any related issues
   - Ensure all tests pass
   - Update the CHANGELOG if applicable

## Development Setup

### Prerequisites
- Python 3.11 or higher
- Git
- Virtual environment tool (venv, conda, etc.)

### Setup Instructions

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/xva-accelerator.git
cd xva-accelerator

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"

# Install pre-commit hooks
pre-commit install
```

## Coding Standards

### Style Guide
- Follow PEP 8 style guidelines
- Use type hints for function signatures
- Write descriptive docstrings (NumPy style)
- Keep functions focused and modular

### Code Formatting
We use the following tools:
- **Black** for code formatting
- **isort** for import sorting
- **flake8** for linting
- **mypy** for type checking

Run before committing:
```bash
black src/ tests/
isort src/ tests/
flake8 src/ tests/
mypy src/
```

### Documentation
- Use NumPy-style docstrings
- Include parameter types and descriptions
- Provide usage examples for public APIs
- Update README.md for significant changes

Example docstring:
```python
def calculate_cva(exposure: np.ndarray, 
                  spread: float,
                  recovery: float = 0.4) -> float:
    """
    Calculate Credit Valuation Adjustment.
    
    Parameters
    ----------
    exposure : np.ndarray
        Expected exposure profile
    spread : float
        Counterparty credit spread in decimal form
    recovery : float, optional
        Recovery rate (default 0.4)
        
    Returns
    -------
    float
        CVA value in currency units
        
    Examples
    --------
    >>> ee = np.array([100, 90, 80, 70])
    >>> cva = calculate_cva(ee, spread=0.02)
    >>> print(f"CVA: ${cva:.2f}")
    """
    pass
```

## Testing

### Running Tests
```bash
# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Run specific test file
pytest tests/test_chebyshev.py -v

# Run tests matching pattern
pytest tests/ -k "chebyshev"
```

### Writing Tests
- Place tests in `tests/` directory
- Name test files as `test_*.py`
- Name test functions as `test_*`
- Use fixtures for common setup
- Aim for >80% code coverage

Example test:
```python
import pytest
import numpy as np
from xva_accelerator.chebyshev import ChebyshevPolynomials

def test_chebyshev_evaluation():
    """Test Chebyshev polynomial evaluation."""
    # T_0(x) = 1
    assert ChebyshevPolynomials.evaluate(0.5, 0) == 1.0
    
    # T_1(x) = x
    assert ChebyshevPolynomials.evaluate(0.5, 1) == 0.5
    
    # T_2(x) = 2x^2 - 1
    x = 0.5
    expected = 2 * x**2 - 1
    actual = ChebyshevPolynomials.evaluate(x, 2)
    assert np.isclose(actual, expected)
```

## Areas Where We Need Help

### High Priority
- **Exotic derivatives pricing engines** (barrier options, Asian options, etc.)
- **Additional market models** (SABR, LMM, Heston)
- **GPU acceleration** using JAX or CUDA
- **Performance optimization** for large portfolios
- **Comprehensive test suite** (especially integration tests)

### Medium Priority
- **Documentation improvements** (tutorials, examples)
- **Visualization tools** for exposure profiles and sensitivities
- **API client libraries** (REST API wrappers)
- **Regulatory reporting** templates (SA-CCR, FRTB)

### Lower Priority
- **Additional valuation adjustments** (MVA, ColVA)
- **Machine learning alternatives** to Chebyshev
- **Real-time market data integration**
- **Portfolio optimization tools**

## Review Process

1. **Initial Review**: Maintainers will review within 1-2 weeks
2. **Feedback**: We may request changes or clarifications
3. **Approval**: Once approved, PR will be merged to main
4. **Release**: Changes included in next release

## Questions?

- Open an issue for general questions
- Email: your.email@example.com
- Twitter: [@de_bose](https://twitter.com/de_bose)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Acknowledgments

Thank you for contributing to XVA Accelerator! Your efforts help advance quantitative finance research and make sophisticated risk management tools accessible to the community.
