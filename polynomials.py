"""
Chebyshev Polynomial Operations
================================

Efficient implementation of Chebyshev polynomials of the first kind
using Clenshaw's recurrence algorithm for fast evaluation.

Author: dbose
"""

import numpy as np
from typing import Union, Tuple, List
from numba import jit


class ChebyshevPolynomials:
    """
    Chebyshev polynomials of the first kind T_n(x) on [-1, 1].
    
    Defined by: T_n(cos(θ)) = cos(nθ)
    
    Recursive formula:
        T_0(x) = 1
        T_1(x) = x
        T_{n+1}(x) = 2x * T_n(x) - T_{n-1}(x)
    
    Orthogonality:
        ∫_{-1}^{1} T_m(x) T_n(x) / √(1-x²) dx = π/2 * δ_{mn}  (for m,n > 0)
    """
    
    @staticmethod
    @jit(nopython=True)
    def evaluate(x: float, n: int) -> float:
        """
        Evaluate Chebyshev polynomial T_n(x) at point x.
        
        Uses three-term recurrence for efficiency:
        T_{n+1}(x) = 2x * T_n(x) - T_{n-1}(x)
        
        Parameters
        ----------
        x : float
            Point at which to evaluate (should be in [-1, 1])
        n : int
            Polynomial order
            
        Returns
        -------
        float
            Value of T_n(x)
        """
        if n == 0:
            return 1.0
        elif n == 1:
            return x
        
        # Use recurrence relation
        T_prev_prev = 1.0  # T_0(x)
        T_prev = x         # T_1(x)
        
        for i in range(2, n + 1):
            T_current = 2.0 * x * T_prev - T_prev_prev
            T_prev_prev = T_prev
            T_prev = T_current
        
        return T_prev
    
    @staticmethod
    @jit(nopython=True)
    def evaluate_array(x: np.ndarray, n: int) -> np.ndarray:
        """
        Evaluate T_n(x) for array of points x.
        
        Parameters
        ----------
        x : np.ndarray
            Array of points at which to evaluate
        n : int
            Polynomial order
            
        Returns
        -------
        np.ndarray
            Array of T_n(x_i) values
        """
        result = np.zeros_like(x)
        for i in range(len(x)):
            result[i] = ChebyshevPolynomials.evaluate(x[i], n)
        return result
    
    @staticmethod
    @jit(nopython=True)
    def evaluate_series(x: float, coefficients: np.ndarray) -> float:
        """
        Evaluate Chebyshev series using Clenshaw's algorithm.
        
        Computes: f(x) ≈ Σ_{n=0}^{N} c_n * T_n(x)
        
        Clenshaw's algorithm is numerically stable and efficient.
        
        Parameters
        ----------
        x : float
            Point at which to evaluate
        coefficients : np.ndarray
            Chebyshev coefficients [c_0, c_1, ..., c_N]
            
        Returns
        -------
        float
            Value of the Chebyshev series at x
        """
        n = len(coefficients)
        if n == 0:
            return 0.0
        if n == 1:
            return coefficients[0]
        
        # Clenshaw recurrence
        b_k_plus_2 = 0.0
        b_k_plus_1 = 0.0
        
        for k in range(n - 1, 0, -1):
            b_k = coefficients[k] + 2.0 * x * b_k_plus_1 - b_k_plus_2
            b_k_plus_2 = b_k_plus_1
            b_k_plus_1 = b_k
        
        return coefficients[0] + x * b_k_plus_1 - b_k_plus_2
    
    @staticmethod
    def compute_coefficients(f_values: np.ndarray, 
                            x_points: np.ndarray = None) -> np.ndarray:
        """
        Compute Chebyshev coefficients from function values.
        
        Uses discrete Chebyshev transform (DCT Type I).
        
        If x_points not provided, assumes Chebyshev-Gauss-Lobatto points:
            x_j = cos(π*j/N) for j = 0, 1, ..., N
        
        Parameters
        ----------
        f_values : np.ndarray
            Function values at Chebyshev points
        x_points : np.ndarray, optional
            Points at which function was evaluated
            
        Returns
        -------
        np.ndarray
            Chebyshev coefficients [c_0, c_1, ..., c_N]
        """
        N = len(f_values) - 1
        
        if x_points is None:
            # Use Chebyshev-Gauss-Lobatto points
            j = np.arange(N + 1)
            x_points = np.cos(np.pi * j / N)
        
        # Compute coefficients using DCT
        coefficients = np.zeros(N + 1)
        
        for n in range(N + 1):
            T_n = ChebyshevPolynomials.evaluate_array(x_points, n)
            
            # Trapezoidal rule with Chebyshev weight
            weights = np.ones(N + 1)
            weights[0] = 0.5
            weights[N] = 0.5
            
            integrand = f_values * T_n * weights
            
            if n == 0:
                coefficients[n] = (1.0 / N) * np.sum(integrand)
            else:
                coefficients[n] = (2.0 / N) * np.sum(integrand)
        
        return coefficients
    
    @staticmethod
    def gauss_lobatto_points(N: int) -> np.ndarray:
        """
        Generate Chebyshev-Gauss-Lobatto points.
        
        These are optimal interpolation points for Chebyshev polynomials.
        
        x_j = cos(π*j/N) for j = 0, 1, ..., N
        
        Parameters
        ----------
        N : int
            Number of points minus 1
            
        Returns
        -------
        np.ndarray
            Chebyshev-Gauss-Lobatto points in [-1, 1]
        """
        j = np.arange(N + 1)
        return np.cos(np.pi * j / N)
    
    @staticmethod
    def transform_to_unit_interval(x: Union[float, np.ndarray],
                                   a: float,
                                   b: float) -> Union[float, np.ndarray]:
        """
        Transform points from [a, b] to [-1, 1].
        
        Linear transformation: y = 2*(x - a)/(b - a) - 1
        
        Parameters
        ----------
        x : float or np.ndarray
            Points in interval [a, b]
        a : float
            Lower bound of interval
        b : float
            Upper bound of interval
            
        Returns
        -------
        float or np.ndarray
            Transformed points in [-1, 1]
        """
        return 2.0 * (x - a) / (b - a) - 1.0
    
    @staticmethod
    def transform_from_unit_interval(y: Union[float, np.ndarray],
                                     a: float,
                                     b: float) -> Union[float, np.ndarray]:
        """
        Transform points from [-1, 1] back to [a, b].
        
        Inverse transformation: x = (b - a)*(y + 1)/2 + a
        
        Parameters
        ----------
        y : float or np.ndarray
            Points in interval [-1, 1]
        a : float
            Lower bound of target interval
        b : float
            Upper bound of target interval
            
        Returns
        -------
        float or np.ndarray
            Transformed points in [a, b]
        """
        return (b - a) * (y + 1.0) / 2.0 + a


class MultivariateChebyshe:
    """
    Multivariate Chebyshev approximation using tensor products.
    
    For function f(x_1, ..., x_d), the approximation is:
    
    f(x_1, ..., x_d) ≈ Σ_{n_1=0}^{N_1} ... Σ_{n_d=0}^{N_d} 
                        c_{n_1,...,n_d} * T_{n_1}(x_1) * ... * T_{n_d}(x_d)
    """
    
    def __init__(self, dimensions: int, max_order: Union[int, List[int]]):
        """
        Initialize multivariate Chebyshev approximation.
        
        Parameters
        ----------
        dimensions : int
            Number of dimensions
        max_order : int or list of int
            Maximum polynomial order (same for all dims or per dimension)
        """
        self.dimensions = dimensions
        
        if isinstance(max_order, int):
            self.max_orders = [max_order] * dimensions
        else:
            assert len(max_order) == dimensions
            self.max_orders = max_order
        
        self.coefficients = None
        self.bounds = None  # Will store [(a_1, b_1), ..., (a_d, b_d)]
    
    def fit(self, 
            X: np.ndarray, 
            y: np.ndarray,
            bounds: List[Tuple[float, float]] = None) -> None:
        """
        Fit Chebyshev tensor coefficients to data.
        
        Parameters
        ----------
        X : np.ndarray
            Training data of shape (n_samples, n_dimensions)
        y : np.ndarray
            Target values of shape (n_samples,)
        bounds : list of tuples
            Bounds for each dimension [(a_1, b_1), ..., (a_d, b_d)]
            If None, inferred from data
        """
        n_samples, n_dims = X.shape
        assert n_dims == self.dimensions
        
        # Determine bounds
        if bounds is None:
            self.bounds = [(X[:, i].min(), X[:, i].max()) for i in range(n_dims)]
        else:
            self.bounds = bounds
        
        # Transform X to [-1, 1]^d
        X_transformed = np.zeros_like(X)
        for i in range(n_dims):
            a, b = self.bounds[i]
            X_transformed[:, i] = ChebyshevPolynomials.transform_to_unit_interval(
                X[:, i], a, b
            )
        
        # Build design matrix
        basis_size = np.prod([n + 1 for n in self.max_orders])
        design_matrix = np.zeros((n_samples, basis_size))
        
        # Generate multi-indices
        multi_indices = self._generate_multi_indices()
        
        for i, multi_idx in enumerate(multi_indices):
            # Compute tensor product basis function
            basis_func = np.ones(n_samples)
            for dim, order in enumerate(multi_idx):
                T_n = ChebyshevPolynomials.evaluate_array(
                    X_transformed[:, dim], order
                )
                basis_func *= T_n
            design_matrix[:, i] = basis_func
        
        # Solve least squares (could add regularization)
        from scipy.linalg import lstsq
        coefficients, residuals, rank, s = lstsq(design_matrix, y)
        
        # Reshape coefficients to tensor
        shape = tuple(n + 1 for n in self.max_orders)
        self.coefficients = coefficients.reshape(shape)
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """
        Predict using fitted Chebyshev approximation.
        
        Parameters
        ----------
        X : np.ndarray
            Points at which to evaluate, shape (n_samples, n_dimensions)
            
        Returns
        -------
        np.ndarray
            Predicted values, shape (n_samples,)
        """
        assert self.coefficients is not None, "Must fit before predict"
        
        n_samples = X.shape[0]
        
        # Transform X to [-1, 1]^d
        X_transformed = np.zeros_like(X)
        for i in range(self.dimensions):
            a, b = self.bounds[i]
            X_transformed[:, i] = ChebyshevPolynomials.transform_to_unit_interval(
                X[:, i], a, b
            )
        
        # Evaluate Chebyshev series
        predictions = np.zeros(n_samples)
        multi_indices = self._generate_multi_indices()
        
        for multi_idx in multi_indices:
            # Get coefficient
            coeff = self.coefficients[multi_idx]
            
            # Compute tensor product basis function
            basis_func = np.ones(n_samples)
            for dim, order in enumerate(multi_idx):
                T_n = ChebyshevPolynomials.evaluate_array(
                    X_transformed[:, dim], order
                )
                basis_func *= T_n
            
            predictions += coeff * basis_func
        
        return predictions
    
    def _generate_multi_indices(self) -> List[Tuple[int, ...]]:
        """Generate all multi-indices for tensor product basis."""
        from itertools import product
        
        ranges = [range(n + 1) for n in self.max_orders]
        return list(product(*ranges))


if __name__ == "__main__":
    # Test Chebyshev polynomials
    print("Testing Chebyshev Polynomials...")
    
    # Test evaluation
    x = 0.5
    for n in range(6):
        value = ChebyshevPolynomials.evaluate(x, n)
        print(f"T_{n}({x}) = {value:.6f}")
    
    # Test series evaluation
    print("\nTesting Clenshaw's algorithm...")
    coeffs = np.array([1.0, 2.0, 3.0, 4.0])
    x = 0.7
    result = ChebyshevPolynomials.evaluate_series(x, coeffs)
    print(f"Series value at x={x}: {result:.6f}")
    
    # Test function approximation
    print("\nTesting function approximation...")
    N = 10
    x_points = ChebyshevPolynomials.gauss_lobatto_points(N)
    f_values = np.exp(x_points)  # Approximate e^x
    
    coeffs = ChebyshevPolynomials.compute_coefficients(f_values, x_points)
    print(f"Chebyshev coefficients: {coeffs[:5]}")
    
    # Test approximation quality
    x_test = np.linspace(-1, 1, 100)
    f_true = np.exp(x_test)
    f_approx = np.array([
        ChebyshevPolynomials.evaluate_series(x, coeffs) for x in x_test
    ])
    error = np.max(np.abs(f_true - f_approx))
    print(f"Maximum approximation error: {error:.2e}")
    
    # Test multivariate approximation
    print("\nTesting multivariate Chebyshev approximation...")
    np.random.seed(42)
    X_train = np.random.uniform(-1, 1, (1000, 2))
    y_train = np.sin(X_train[:, 0]) * np.cos(X_train[:, 1])
    
    cheb_multi = MultivariateChebyshe(dimensions=2, max_order=10)
    cheb_multi.fit(X_train, y_train)
    
    X_test = np.random.uniform(-1, 1, (100, 2))
    y_true = np.sin(X_test[:, 0]) * np.cos(X_test[:, 1])
    y_pred = cheb_multi.predict(X_test)
    
    rmse = np.sqrt(np.mean((y_true - y_pred)**2))
    print(f"RMSE on test set: {rmse:.6f}")
    
    print("\nAll tests completed!")
