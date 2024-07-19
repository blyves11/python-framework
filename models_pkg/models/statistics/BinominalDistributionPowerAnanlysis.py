import numpy as np
import scipy.stats as stats


"The power of a statistical test indicates its ability to detect an effect if the effect truly exists"



def calculate_power(p_A, p_B, n_A, n_B, alpha, alternative='two-sided'):
    """
    Calculate the power of a two-sample z-test for comparing proportions.

    Parameters:
    - p_A (float): True probability of True outcomes for condition A.
    - p_B (float): True probability of True outcomes for condition B.
    - n_A (int): Sample size of condition A.
    - n_B (int): Sample size of condition B.
    - alpha (float): Significance level.
    - alternative (str): Specifies the alternative hypothesis.
                         Can be 'two-sided', 'less' or 'greater'.

    Returns:
    - power (float): The calculated power of the test.
    """
    pooled_prob = (p_A * n_A + p_B * n_B) / (n_A + n_B)
    pooled_se = np.sqrt(pooled_prob * (1 - pooled_prob) * (1 / n_A + 1 / n_B))
    z_critical = stats.norm.ppf(1 - alpha)
    effect_size = np.abs(p_A - p_B)
    non_central_param = effect_size / pooled_se

    if alternative == 'two-sided':
        power = 1 - stats.norm.cdf(z_critical - non_central_param)
    elif alternative == 'less':
        power = stats.norm.cdf(z_critical - non_central_param)
    elif alternative == 'greater':
        power = 1 - stats.norm.cdf(non_central_param)
    else:
        raise ValueError("Invalid alternative hypothesis. It should be 'two-sided', 'less' or 'greater'.")

    return power

# Example usage:
p_A = 0.3  # True probability of True outcomes for condition A
p_B = 0 # True probability of True outcomes for condition B
n_A = 10  # Sample size of condition A
n_B = 10  # Sample size of condition B
alpha = 0.05  # Significance level
alternative = 'less'  # One-sided test b less than A (alternative='greater')

# Calculate power
power = calculate_power(p_A, p_B, n_A, n_B, alpha, alternative=alternative)
print("Power of the test (one-sided, alternative='greater'):", power)
