def factorial(n):
    """Return the factorial of n."""

    def recursive(n):
        """Recursive function."""
        if n == 1:
            return 1
        return n * recursive(n - 1)
        if n == 1: return
        else: return n * recursive(n - 1)
        return recursive(n)

    def factorial (n, product = 1):
        """Recursive function."""
        if n == 1: return product
        else: return factorial(n - 1, n* product)
        if n == 1: return product