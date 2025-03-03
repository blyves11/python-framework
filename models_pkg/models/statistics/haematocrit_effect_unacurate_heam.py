import numpy as np
import matplotlib.pyplot as plt

# Parameters for hematocrit distribution
mean_men = 47
std_men =  5  # Approximate standard deviation
mean_women = 42
std_women = 5
mean_children = 40
std_children = 2

# Number of samples to generate for each group
n_men = 500
n_women = 500
n_children = 500

crp_mean = 50
cpr_std = crp_mean*0.08

# Generate random samples
hematocrit_men = np.random.normal(mean_men, std_men, n_men)
hematocrit_women = np.random.normal(mean_women, std_women, n_women)
hematocrit_children = np.random.normal(mean_children, std_children, n_children)

crp_blood = np.random.normal(crp_mean, cpr_std, n_men)


crp_measurement_serum_men = crp_blood/(1-hematocrit_men/100)
crp_measurement_serum_women = crp_blood/(1-hematocrit_women/100)
crp_measurement_serum_children = crp_blood/(1-hematocrit_children/100)


print(np.std(crp_measurement_serum_men)/np.mean(crp_measurement_serum_men))
print(np.std(crp_measurement_serum_women)/np.mean(crp_measurement_serum_women))
print(np.std(crp_measurement_serum_children)/np.mean(crp_measurement_serum_children))


# Combine all groups
hematocrit_combined = np.concatenate([hematocrit_men, hematocrit_women, hematocrit_children])

# Plot the distribution
plt.hist(hematocrit_combined, bins=50, alpha=0.7, color='blue', label='Combined Distribution')
plt.axvline(x=mean_men, color='red', linestyle='--', label='Mean Men')
plt.axvline(x=mean_women, color='green', linestyle='--', label='Mean Women')
plt.axvline(x=mean_children, color='orange', linestyle='--', label='Mean Children')
plt.xlabel('Hematocrit (%)')
plt.ylabel('Frequency')
plt.title('Distribution of Hematocrit Values')
plt.legend()
plt.show()
