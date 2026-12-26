import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    n = len(x)
    sum = 0
    for i in x:
        sum += i
    mean = sum / n

    abs_sq_sum = 0

    for i in x:
        abs_sq_sum += (i - mean) * (i - mean)
        
    variance = abs_sq_sum / (n - 1)  

    std = variance ** 0.5

    ans = {"variance":variance, "standard_deviation":std}

    return ans