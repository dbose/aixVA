# Quick Start Guide

Get up and running with XVA Accelerator in 5 minutes!

## Prerequisites

- Python 3.11 or higher
- pip (Python package manager)
- Git

Check your Python version:
```bash
python --version
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/xva-accelerator.git
cd xva-accelerator
```

### 2. Create Virtual Environment

**On Linux/macOS:**
```bash
python -m venv venv
source venv/bin/activate
```

**On Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

**Basic installation:**
```bash
pip install -r requirements.txt
pip install -e .
```

**With development tools:**
```bash
pip install -e ".[dev]"
```

**With GPU support (optional):**
```bash
pip install -e ".[gpu]"
```

## Run Your First Example

### Example 1: Simple CVA Calculation

Create a file `my_first_cva.py`:

```python
import numpy as np
from examples.cva_example import Portfolio, SimpleSwap, SimpleCVACalculator

# Create a portfolio
portfolio = Portfolio()

# Add a 10-year interest rate swap
swap = SimpleSwap(
    notional=10_000_000,
    fixed_rate=0.03,
    maturity=10.0,
    pay_fixed=True
)
portfolio.add_trade(swap)

# Calculate CVA
cva_calc = SimpleCVACalculator(
    portfolio=portfolio,
    counterparty_spread=0.02,  # 200 bps
    recovery_rate=0.40,
    num_scenarios=5000
)

result = cva_calc.calculate_cva()

print(f"CVA: ${result['cva']:,.2f}")
print(f"Time: {result['computation_time']:.3f}s")
```

Run it:
```bash
python my_first_cva.py
```

### Example 2: Chebyshev Acceleration

```python
from examples.cva_example import (
    Portfolio, SimpleSwap, SimpleCVACalculator, 
    ChebyshevCVAAccelerator
)

# Create portfolio (same as above)
portfolio = Portfolio()
swap = SimpleSwap(10_000_000, 0.03, 10.0, True)
portfolio.add_trade(swap)

# Set up CVA calculator
cva_calc = SimpleCVACalculator(
    portfolio=portfolio,
    counterparty_spread=0.02,
    recovery_rate=0.40,
    num_scenarios=5000
)

# Create accelerator
accelerator = ChebyshevCVAAccelerator(
    base_calculator=cva_calc,
    polynomial_order=10,
    training_scenarios=1000
)

# Train once
accelerator.train()

# Now calculate with many scenarios (fast!)
result = accelerator.calculate_cva_fast(num_scenarios=20000)

print(f"CVA (Accelerated): ${result['cva']:,.2f}")
print(f"Time: {result['computation_time']:.3f}s")
```

### Example 3: Run Complete Demo

```bash
python examples/cva_example.py
```

This will:
1. Create a 3-swap portfolio
2. Calculate CVA using standard Monte Carlo
3. Train Chebyshev accelerator
4. Calculate CVA with acceleration (4x more scenarios)
5. Generate comparison plots

## Key Concepts

### CVA (Credit Valuation Adjustment)

CVA measures the cost of counterparty credit risk:

```
CVA = LGD × ∑ EE(t) × D(t) × PD(t)
```

Where:
- **LGD**: Loss Given Default (typically 60%)
- **EE(t)**: Expected Exposure at time t
- **D(t)**: Discount factor
- **PD(t)**: Probability of Default

### Chebyshev Acceleration

Instead of pricing each trade in every scenario (slow), we:

1. **Train**: Price trades in ~1,000 scenarios, fit Chebyshev polynomials
2. **Evaluate**: Use polynomial approximation for remaining scenarios (fast!)

This achieves 50-100x speedup for complex portfolios.

## Project Structure

```
xva-accelerator/
├── src/                    # Source code
│   ├── core/              # CVA, FVA, KVA engines
│   ├── models/            # Market models
│   ├── chebyshev/         # Chebyshev acceleration
│   ├── pricing/           # Trade pricing
│   └── utils/             # Utilities
├── tests/                 # Test suite
├── examples/              # Example scripts
├── notebooks/             # Jupyter notebooks
└── docs/                  # Documentation
```

## Next Steps

### Learn More
- Read the [Mathematical Framework](docs/XVA_MATHEMATICAL_FRAMEWORK.md)
- Explore [Examples](examples/)
- Check [API Documentation](docs/api/)

### Tutorials
1. [Basic CVA Calculation](notebooks/01_basic_cva.ipynb)
2. [Chebyshev Acceleration](notebooks/02_chebyshev.ipynb)
3. [Multi-Asset Portfolios](notebooks/03_multi_asset.ipynb)
4. [Wrong-Way Risk](notebooks/04_wrong_way_risk.ipynb)

### Development
- Read [Contributing Guidelines](CONTRIBUTING.md)
- Check [Open Issues](https://github.com/yourusername/xva-accelerator/issues)
- Join discussions

## Testing

Run tests to verify installation:

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Run specific test
pytest tests/test_chebyshev.py -v
```

## Common Issues

### Issue: ImportError for numba

**Solution:**
```bash
pip install numba --force-reinstall
```

### Issue: QuantLib not found

**Solution on Ubuntu/Debian:**
```bash
sudo apt-get install libquantlib0-dev
pip install QuantLib-Python
```

**Solution on macOS:**
```bash
brew install quantlib
pip install QuantLib-Python
```

### Issue: Slow performance

**Solutions:**
1. Install with Numba JIT compilation (already included)
2. Use GPU acceleration:
   ```bash
   pip install -e ".[gpu]"
   ```
3. Reduce number of scenarios for testing
4. Use Chebyshev acceleration

## Performance Tips

### 1. Use Appropriate Scenario Counts

**Development/Testing:**
```python
num_scenarios = 1000  # Fast, good for testing
```

**Production:**
```python
num_scenarios = 50000  # Accurate, use with Chebyshev
```

### 2. Leverage Chebyshev for Large Portfolios

For portfolios with 100+ trades:
```python
# Train once with modest scenarios
accelerator.train(training_scenarios=2000)

# Evaluate with many scenarios
result = accelerator.calculate_cva_fast(num_scenarios=100000)
```

### 3. Use Vectorization

Always work with NumPy arrays:
```python
# Good ✓
exposures = np.maximum(portfolio_values, 0.0)

# Bad ✗
exposures = [max(v, 0.0) for v in portfolio_values]
```

### 4. Profile Your Code

Find bottlenecks:
```bash
python -m cProfile -o profile.stats your_script.py
python -m pstats profile.stats
```

## Getting Help

- **Documentation**: See [docs/](docs/)
- **Issues**: [GitHub Issues](https://github.com/yourusername/xva-accelerator/issues)
- **Email**: your.email@example.com
- **Twitter**: [@de_bose](https://twitter.com/de_bose)

## What's Next?

Ready to dive deeper? Check out:

1. **[Mathematical Framework](docs/XVA_MATHEMATICAL_FRAMEWORK.md)** - Complete theory
2. **[API Reference](docs/api/README.md)** - Detailed API docs
3. **[Examples](examples/README.md)** - More examples
4. **[Contributing](CONTRIBUTING.md)** - Join development

---

**Happy Computing!** 🚀

Built with ❤️ for the quantitative finance community
