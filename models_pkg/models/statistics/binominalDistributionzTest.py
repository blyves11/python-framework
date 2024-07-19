import numpy as np
import scipy.stats as stats

def calculate_p_value(p_A, p_B, n_A, n_B, alternative='two-sided'):
    """
    Calculate the p-value for a two-sample z-test for comparing proportions.

    Parameters:
    - p_A (float): Proportion of True outcomes for condition A.
    - p_B (float): Proportion of True outcomes for condition B.
    - n_A (int): Sample size of condition A.
    - n_B (int): Sample size of condition B.
    - alternative (str): Specifies the alternative hypothesis.
                         Can be 'two-sided', 'less' or 'greater'.

    Returns:
    - p_value (float): The calculated p-value.
    """
    pooled_prob = (p_A * n_A + p_B * n_B) / (n_A + n_B)
    pooled_se = np.sqrt(pooled_prob * (1 - pooled_prob) * (1 / n_A + 1 / n_B))
    z = (p_A - p_B) / pooled_se

    if alternative == 'two-sided':
        p_value = 2 * (1 - stats.norm.cdf(abs(z)))
    elif alternative == 'less':
        p_value = stats.norm.cdf(z)
    elif alternative == 'greater':
        p_value = 1 - stats.norm.cdf(z)
    else:
        raise ValueError("Invalid alternative hypothesis. It should be 'two-sided', 'less' or 'greater'.")

    return p_value

# Example usage:
p_A = 0.3  # Proportion of True outcomes for condition A
p_B = 0  # Proportion of True outcomes for condition B
n_A = 10  # Sample size of condition A
n_B = 10  # Sample size of condition B

# Calculate p-value (one-sided, alternative='greater')
p_value = calculate_p_value(p_A, p_B, n_A, n_B, alternative='less')
print("P-value (one-sided, alternative='less'):", p_value)
