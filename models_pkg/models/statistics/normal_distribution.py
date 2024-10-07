import numpy as np
from scipy import stats
import matplotlib.pylab as plt


# s = np.random.normal(1,0.25,10000)
# count, bins, ignored = plt.hist(s, 30, density=True)
# plt.show()



for starting_cv in [0.05,0.12,0.2]:
    cv = []
    s_tot = np.zeros(10000)

    for i in range(1,30):
        s = np.random.normal(1,starting_cv,10000)
        s_tot = s_tot + s

        cv.append(np.std(s_tot/i)/np.mean(s_tot/i))

    plt.plot(range(1,30),cv,label = starting_cv)
    plt.plot(range(1,30),starting_cv/np.sqrt(np.arange(1,30)),label = starting_cv)

plt.axhline(0.1)
plt.legend()
plt.show()

print(np.sqrt(np.arange(1,5)))
# total = (s1  + s2 + s3) / 3
# print("mean", np.mean(total))
# print("std", np.std(total))
# print("cv",np.std(total)/ np.mean(total))

# count, bins, ignored = plt.hist(s, 30, density=True)
# plt.show()