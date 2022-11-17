import matplotlib.pyplot as plt
import numpy as np

y1 = np.asarray([6.31327311e-07 ,6.97774251e-07, 6.01155599e-07 ,8.56160482e-07 ,8.18461100e-07 ,4.09647624e-07, 4.81648763e-07 ])
y2 = np.asarray([4.76684570e-07, 2.96834310e-07, 3.36914062e-07, 1.69881185e-07, 2.61433919e-07, 3.80655924e-07, 2.21964518e-07, 2.87475586e-07, 9.94873047e-08])
y3 = np.asarray([1.74865723e-06 ,1.78019206e-06 ,2.54272461e-06 ,2.08190918e-06 ,4.03279622e-06 ,4.76399740e-06, 2.49206543e-06, 3.26538086e-06 ,3.46089681e-06])
y4 = np.asarray([7.17569987e-07,9.83479818e-07 ,1.91569010e-06  ,1.26078288e-06 ,8.73413086e-07 ,5.21240234e-07, 8.32519531e-07, 6.95800781e-07])
y5 = np.asarray([7.430e-07, 7.770e-07, 6.610e-07, 1.717e-06 ,1.522e-06, 1.420e-06 ,6.930e-07, 5.440e-07, 1.299e-06 ,3.204e-06 ,1.684e-06 ,5.210e-07 ,1.155e-06 ,1.490e-06])
y6 = np.asarray([5.79e-07, 7.58e-07, 7.14e-07, 5.08e-07, 7.40e-08, 5.10e-07, 6.05e-07, 6.73e-07 ,3.20e-07, 4.89e-07, 4.52e-07])
y7 = np.asarray([7.14925130e-07, 7.52970378e-07, 4.99267578e-07, 7.27539063e-07,3.61328125e-07, 2.42716471e-07, 5.26733398e-07, 1.29699707e-06, 8.12581380e-07])
y8 = np.asarray([0.88887065, 1.31927118, 0.79185817,1.20348099, 0.84595395, 0.95056506,0.99445625, 1.05126677, 0.95427698,0.9797622 , 1.12293783, 0.89729998,1.00513833, 1.05737144, 0.93749023])
y9 = np.asarray([0.96830715, 0.87295694, 1.15873591, 1.12315842, 0.89822513, 0.97861645,1.26251124, 0.92588153, 0.81160723,0.54951923, 1.92288462, 0.52759615,0.34326888, 1.42000246, 1.23672866])

# print(np.mean(y1))
# print(np.mean(y2))
# print(np.mean(y3))
# print(np.mean(y4))
# print(np.mean(y5))
# print(np.mean(y6))

hist = np.concatenate((y1/np.mean(y1),
               y2/np.mean(y2),
               y3/np.mean(y3),
               y4/np.mean(y4),
               y5/np.mean(y5),
               y6/np.mean(y6),
               y7/np.mean(y7)))

x1 = np.zeros(np.shape(y1))
x2 = np.ones(np.shape(y2))
x3 = np.full(np.shape(y3),2)
x4 = np.full(np.shape(y4),3)
x5 = np.full(np.shape(y5),4)
x6 = np.full(np.shape(y6),5)
x7 = np.full(np.shape(y7),6)
x8 = np.full(np.shape(y8),7)
x9 = np.full(np.shape(y9),8)

plt.plot(x1,y1/np.mean(y1), 'o', color = 'C0')
plt.plot(x2,y2/np.mean(y2), 'o', color = 'C0')
plt.plot(x3,y3/np.mean(y3), 'o', color = 'C1')
plt.plot(x4,y4/np.mean(y4), 'o', color = 'C1')
plt.plot(x5,y5/np.mean(y5), 'o', color = 'C2')
plt.plot(x6,y6/np.mean(y6), 'o', color = 'C2')
plt.plot(x7,y7/np.mean(y7), 'o', color = 'C3')
plt.plot(x8,y8, 'o', color = 'C3')
plt.plot(x9,y9, 'o', color = 'C3')


print(10/np.shape(hist)[0])
plt.show()
plt.hist(hist,bins = 20)
plt.show()
