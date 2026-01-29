# Changelog

All notable changes to XVA Accelerator will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial project structure
- Core Chebyshev polynomial implementation with Clenshaw's algorithm
- Multivariate Chebyshev approximation using tensor products
- Basic CVA calculation framework
- Chebyshev acceleration for CVA computation
- Monte Carlo scenario generation
- Simple market models (Vasicek for rates)
- Comprehensive mathematical documentation (XVA_MATHEMATICAL_FRAMEWORK.md)
- Example scripts demonstrating CVA calculation
- Unit tests for Chebyshev polynomials
- Project documentation (README, CONTRIBUTING, LICENSE)

### Planned for v0.1.0
- [ ] Complete CVA engine implementation
- [ ] FVA calculation module
- [ ] KVA calculation module (SA-CCR approach)
- [ ] Interest rate models (Hull-White, LMM)
- [ ] Trade pricing library (swaps, options, CDS)
- [ ] Netting and collateral modeling
- [ ] Exposure profile calculation
- [ ] Comprehensive test suite
- [ ] API documentation
- [ ] Tutorial notebooks

### Planned for v0.2.0
- [ ] GPU acceleration using JAX
- [ ] Sparse tensor grids (Smolyak construction)
- [ ] Wrong-way risk modeling
- [ ] Advanced market models (SABR, Heston)
- [ ] Exotic derivatives pricing
- [ ] REST API with FastAPI
- [ ] Real-time calculation dashboard

### Planned for v0.3.0
- [ ] Neural network alternatives to Chebyshev
- [ ] Reinforcement learning for collateral optimization
- [ ] Automated model selection
- [ ] Active learning for adaptive refinement
- [ ] Distributed computing support
- [ ] Portfolio optimization tools
- [ ] Regulatory reporting templates

## [0.1.0] - TBD

### Added
- Initial release
- Core XVA calculation engines (CVA, FVA, KVA)
- Chebyshev tensor approximation
- Basic market models
- Example scripts and documentation

---

## Version History

### Version Numbering
We use semantic versioning: MAJOR.MINOR.PATCH

- **MAJOR**: Incompatible API changes
- **MINOR**: New functionality in a backward-compatible manner
- **PATCH**: Backward-compatible bug fixes

### Release Schedule
- **Alpha**: Internal testing (v0.1.x)
- **Beta**: Public testing (v0.2.x - v0.9.x)
- **Stable**: Production ready (v1.0.0+)

---

## Links
- [GitHub Repository](https://github.com/yourusername/xva-accelerator)
- [Issue Tracker](https://github.com/yourusername/xva-accelerator/issues)
- [Documentation](https://xva-accelerator.readthedocs.io)
