import numpy as np
from scipy import stats
import matplotlib.pylab as plt

def levenes_test(data_1, data_2):

    data_1_var_from_mean = abs(data_1 - np.mean(data_1))
    data_2_var_from_mean = abs(data_2 - np.mean(data_2))

    statistics, pvalue = stats.ttest_ind(data_1_var_from_mean,data_2_var_from_mean)

    return pvalue




sample_size_array = np.arange(10,21,10) #4,40,12
sample_size_array = [10]
coeficient_of_variation_1 = 0.03 #0.1
coeficient_of_variation_2 = 0.12 #0.3
alpha_array = np.linspace(0.01,0.05,20)
Power = []
# for alpha in alpha_array:
#
#     #Power = []
#
#     for sample_size in sample_size_array:
#         number_of_test = 1000
#
#
#
#         results_1 = np.random.normal(1,coeficient_of_variation_1,(number_of_test,sample_size))
#         results_2 = np.random.normal(1,coeficient_of_variation_2,(number_of_test,sample_size))
#
#
#
#         test_results = np.empty(number_of_test)
#
#         for test in range(number_of_test):
#
#             test_results[test] = levenes_test(results_1[test,:],results_2[test,:])
#
#
#         Power.append(np.size(test_results[test_results < alpha])/number_of_test)
#
#         plt.plot(alpha_array,1-np.asarray(Power))
#
#     #plt.plot(sample_size_array,Power,label = "alpha: "+ str(alpha))
#
#



for sample_size in sample_size_array:

    Power = []
    Power2 = []

    for alpha in alpha_array:
        number_of_test = 1000



        results_1 = np.random.normal(1,coeficient_of_variation_1,(number_of_test,sample_size))
        results_2 = np.random.normal(1,coeficient_of_variation_2,(number_of_test,sample_size))



        test_results = np.empty(number_of_test)

        for test in range(number_of_test):

            test_results[test] = levenes_test(results_1[test,:],results_2[test,:])


        Power.append(np.size(test_results[test_results < alpha])/number_of_test)
        print(test_results)


    plt.plot(alpha_array,1-np.asarray(Power), label = sample_size)

    #plt.plot(sample_size_array,Power,label = "alpha: "+ str(alpha))



#plt.plot(alpha_array,1-np.asarray(Power))
plt.xlabel("actually the same distributian but we say its different")
plt.ylabel("actually different distribution but we say its same")
plt.legend()
plt.show()
