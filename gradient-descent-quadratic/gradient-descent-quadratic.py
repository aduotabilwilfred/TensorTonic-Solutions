def gradient_descent_quadratic(a: float, b: float, c: float, x0: float, lr: float, steps: int) -> float:
    """
    Returns the final scalar x after the requested iterations.
    """
    x = x0
    for step in range(steps):
        # derivative = 2*x*a + 1*b since we are dealing with a quadratic
        x = x - lr*(2*a*x + 1*b)    
    return x 