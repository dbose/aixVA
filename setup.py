"""
Setup configuration for XVA Accelerator
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the README file
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

# Read requirements
requirements_file = Path(__file__).parent / "requirements.txt"
requirements = []
if requirements_file.exists():
    with open(requirements_file) as f:
        requirements = [
            line.strip() for line in f 
            if line.strip() and not line.startswith('#')
        ]

setup(
    name="xva-accelerator",
    version="0.1.0",
    author="dbose",
    author_email="your.email@example.com",
    description="AI-Powered XVA Calculation Engine with Chebyshev Tensor Acceleration",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/xva-accelerator",
    project_urls={
        "Bug Tracker": "https://github.com/yourusername/xva-accelerator/issues",
        "Documentation": "https://xva-accelerator.readthedocs.io",
        "Source Code": "https://github.com/yourusername/xva-accelerator",
    },
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Financial and Insurance Industry",
        "Intended Audience :: Science/Research",
        "Topic :: Office/Business :: Financial",
        "Topic :: Scientific/Engineering :: Mathematics",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.11",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
            "black>=23.7.0",
            "flake8>=6.0.0",
            "mypy>=1.4.0",
            "isort>=5.12.0",
            "pre-commit>=3.3.0",
        ],
        "docs": [
            "sphinx>=7.0.0",
            "sphinx-rtd-theme>=1.2.0",
            "nbsphinx>=0.9.0",
        ],
        "gpu": [
            "jax[cuda11_pip]>=0.4.13",
            "jaxlib>=0.4.13",
        ],
        "ml": [
            "tensorflow>=2.13.0",
            "torch>=2.0.0",
        ],
        "all": [
            "pytest>=7.4.0",
            "black>=23.7.0",
            "sphinx>=7.0.0",
            "jax[cuda11_pip]>=0.4.13",
            "tensorflow>=2.13.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "xva-cli=xva_accelerator.cli:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
    keywords=[
        "xva", "cva", "fva", "kva", "counterparty credit risk",
        "quantitative finance", "derivatives", "monte carlo",
        "chebyshev", "tensor approximation", "machine learning",
        "computational finance", "risk management"
    ],
)
