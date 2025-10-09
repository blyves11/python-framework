import numpy as np
import matplotlib.pylab as plt


def concentration_RTR(T_0,R1_0,R2_0,K_1,K_2):

    """calculcates the concentration of receptor-target-receptor in equilibrium

    :param T_0: initial (=total) concentration of target
    :param R1_0: initial (=total) concentration of Receptor 1
    :param R1_0: initial (=total) concentration of Receptor 1
    :param K_1: Equilibrium konstant of the R_1-T interaction in solution
    :param K_2: Equilibrium konstant of the R_1-T interaction in solution

    :returns: the concentration of receptor-target-receptor in equilibrium


    """



    RTR = 1/(4. * T_0) * (K_1 * (K_2 + R2_0 + T_0) + (R1_0 + T_0) * (K_2 + R2_0 + T_0) \
                          + np.sqrt((K_1**2 + (R1_0 - T_0)**2 + 2 * K_1 * (R1_0 + T_0)) \
                                    * (K_2**2 + (R2_0 - T_0)**2 + 2 * K_2 * (R2_0 + T_0))) \
                          - np.sqrt(2) * T_0 \
                          * np.sqrt(-4 * R1_0 * R2_0 + ((K_1 + R1_0 + T_0)**2 \
                                                        * (K_2 + R2_0 + T_0)**2)/T_0**2 \
                                    +((K_1 + R1_0 + T_0) * (K_2 + R2_0 + T_0) * np.sqrt((K_1**2 + (R1_0 - T_0)**2 \
                                                                                         + 2 * K_1 * (R1_0 + T_0)) * (K_2**2 + (R2_0 - T_0)**2 + 2 * K_2 * (R2_0 + T_0))))/T_0**2 \
                                    - 2* (K_2**2 * R1_0 + R2_0 * ((K_1 + R1_0)**2 + R1_0 * R2_0) \
                                          + 2 * (K_1 + R1_0) * R2_0 * T_0 + (R1_0 + R2_0) * T_0**2 \
                                          + 2 * K_2 * R1_0 * (R2_0 + T_0))/T_0))

    return RTR


def concentration_RR(R1_0,R2_0,K):
    RR = 1/2 *(R1_0 + R2_0 + K - np.sqrt((R1_0+R2_0+K)**2 - 4 * R1_0 *R2_0))

    return RR

def percentage_non_singles_RR(P_1,P_2,K,m_1,m_2):
    R1_0 = m_1 * P_1
    R2_0 = m_2 * P_2

    RR = concentration_RR(R1_0,R2_0,K)


    p_1 = RR/R1_0
    p_2 = RR/R2_0


    probablility_singlets_1 =  (1 - p_1)**(m_1)
    probablility_singlets_2 =  (1 - p_2)**(m_2)

    return (1 - probablility_singlets_1), (1 - probablility_singlets_2)

def percentage_non_singles(T_0,P_1,P_2,K_1,K_2,m_1,m_2):


    R1_0 = m_1 * P_1
    R2_0 = m_2 * P_2
    RTR = concentration_RTR(T_0,R1_0,R2_0,K_1,K_2)
    p_1 = RTR/R1_0
    p_2 = RTR/R2_0



    probablility_singlets_1 =  (1 - p_1)**(m_1)
    probablility_singlets_2 =  (1 - p_2)**(m_2)

    return (1 - probablility_singlets_1), (1 - probablility_singlets_2)

#4.5 *10^9 * 1000/(6.02214076*10^23)/2/3
#
# K_1=3e-8
# K_2=1.3e-9
# P_1 = 1/3*1e-12
# P_2 = 1/3*1e-12
#
# m_1 = 1200
#
#
# for m_1 in [240,600,840,1200]:
# #for P_1 in [1e-9,100e-12,10e-12,1e-12,0.1e-12]:
# #m_1 = 1200
# # for K_1 in [1e-9,10e-9,100e-9]:
#     m_2 = m_1
#     #P_1=P_1/3
#     #P_2 = P_1
#     #K_2 = K_1
#
#     T_0 = np.logspace(-3,-15,100)
#     plt.plot(T_0,percentage_non_singles(T_0,P_1,P_2,K_1,K_2,m_1,m_2)[0])
#     plt.semilogx()
# plt.show()















# K_1=3e-8
# K_2=1.3e-9
# P_1 = 1e-12
# P_2 = 1e-12
# for m_1 in [240,600,840,1200]:
#     m_2=m_1
#     T_0 = np.logspace(-3,-15,100)
#     plt.plot(T_0,percentage_non_singles(T_0,P_1,P_2,K_1,K_2,m_1,m_2)[0])
#     plt.semilogx()
#
# plt.show()
#particle particl not mediated binding
#
# fig = plt.figure()
#
# P_1 = 1 * 10**(-12)
# P_2 = 10 * 10**(-15)
# K_1 = 30 * 10**-12
# K_2 = 30 * 10**-12
# m_1 = 50
# m_2 = 1000
# K_ns = 10**-9
#
# # T_0 = np.linspace(10**-12,10**-3)
# T_0 = np.logspace(-13,-10,50)
#
# p_s = percentage_non_singles(T_0,P_1,P_2,K_1,K_2,m_1,m_2)
# p_ns = percentage_non_singles_RR(P_1,P_2,K_ns,m_1,m_2)
# #print(p)
# p_s = p_s[0]
# p_ns = p_ns[0]
# print(p_ns)
# # plt.plot(T_0,p_s,label = 's 1000')
# plt.semilogx(T_0,p_s,label = 's 300')
# plt.axhline(p_ns, color = 'C3', label = 'ns 300')
# # plt.plot(T_0,p_ns,label = 's 1200')
#
#
#
# m_old = m_1
# m_1 = 1
# P_1 = P_1 *m_old/m_1
# m_2 = 1000
#
#
#
#
# p_s = percentage_non_singles(T_0,P_1,P_2,K_1,K_2,m_1,m_2)
# p_ns = percentage_non_singles_RR(P_1,P_2,K_ns,m_1,m_2)
# #print(p)
# p_s = p_s[0]
# p_ns = p_ns[0]
# print(p_ns)
# # plt.plot(T_0,p_s,label = 's 100')
# plt.semilogx(T_0,p_s,label = 's 100')
# plt.axhline(p_ns, color = 'C4',label = 'ns 100')
# # plt.plot(T_0,p_ns,label = 's 1200')
# plt.legend()
# plt.show()
#
#


##############################
#particle particl with mediated ns
############################
# fig = plt.figure()
#
# P_1 = 1.5 * 10**(-12)
# P_2 = 1.5 * 10**(-12)
# K_1 = 3 * 10**-8
# K_2 = 1.3 * 10**-9
# m_1 = 1000
# m_2 = m_1
#
# T_0 = np.logspace(-15,-3,50)
#
# p = percentage_non_singles(T_0,P_1,P_2,K_1,K_2,m_1,m_2)
# #print(p)
# p = p[0]
# plt.semilogx(T_0,p,label = 's 1200')
#
#
#
#
# K_1 = 1 * 10**-5
# K_2 = 1 * 10**-5
#
# T_0 = np.logspace(-6,0,50)
#
# p = percentage_non_singles(T_0,P_1,P_2,K_1,K_2,m_1,m_2)
# #print(p)
# p = p[0]
#
#
# plt.semilogx(T_0,p, label = 'ns 10')
#
#
#
# P_1 = 1.5 * 10**(-12)
# P_2 = 1.5 * 10**(-12)
# K_1 = 3 * 10**-8
# K_2 = 1.3 * 10**-9
# m_1 = 1000
# m_2 = m_1
#
# T_0 = np.logspace(-15,-3,50)
#
# p = percentage_non_singles(T_0,P_1,P_2,K_1,K_2,m_1,m_2)
# #print(p)
# p = p[0]
# plt.semilogx(T_0,p,label = 's 10')
#
#
#
#
# K_1 = 1 * 10**-3
# K_2 = 1 * 10**-3
#
# T_0 = np.logspace(-6,0,50)
#
# p = percentage_non_singles(T_0,P_1,P_2,K_1,K_2,m_1,m_2)
# #print(p)
# p = p[0]
#
#
# plt.semilogx(T_0,p, label = 'ns 10')
#
# plt.legend()
# plt.show()
#

from pytexit import py2tex
py2tex('RTR = 1/(4. * T_0) * (K_1 * (K_2 + R2_0 + T_0) + (R1_0 + T_0) * (K_2 + R2_0 + T_0)  + np.sqrt((K_1**2 + (R1_0 - T_0)**2 + 2 * K_1 * (R1_0 + T_0))  * (K_2**2 + (R2_0 - T_0)**2 + 2 * K_2 * (R2_0 + T_0)))  - np.sqrt(2) * T_0    * np.sqrt(-4 * R1_0 * R2_0 + ((K_1 + R1_0 + T_0)**2   * (K_2 + R2_0 + T_0)**2)/T_0**2    +((K_1 + R1_0 + T_0) * (K_2 + R2_0 + T_0) * np.sqrt((K_1**2 + (R1_0 - T_0)**2  + 2 * K_1 * (R1_0 + T_0)) * (K_2**2 + (R2_0 - T_0)**2 + 2 * K_2 * (R2_0 + T_0))))/T_0**2   - 2* (K_2**2 * R1_0 + R2_0 * ((K_1 + R1_0)**2 + R1_0 * R2_0)    + 2 * (K_1 + R1_0) * R2_0 * T_0 + (R1_0 + R2_0) * T_0**2  + 2 * K_2 * R1_0 * (R2_0 + T_0))/T_0))')