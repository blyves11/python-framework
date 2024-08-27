import numpy as np
from scipy import stats
import matplotlib.pylab as plt

n = 100
true_data = np.linspace(0.5,50,n)


reference_CV = 0.1
relative_error_ref = np.random.normal(1,reference_CV,n)
reference = true_data + true_data*relative_error_ref

method_CV = 0.1
relative_error_method = np.random.normal(1,reference_CV,n)
method = true_data + true_data*relative_error_method

plt.plot(reference,method, linestyle = 'None', marker = 'o')
plt.xlabel('referecne')
plt.xlabel('method')
plt.show()

print(np.std((reference-method)/reference))
print(np.mean((reference-method)/reference))