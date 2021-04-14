from sven_pkg.sven import sven_figure_settings
import matplotlib.pyplot as plt
import scipy.optimize
import pandas as pd

df1 = pd.read_excel(r'Z:\alex_yves\Experiments_confidential\Sven Thumann\ST002 Flow Rate Comparison (Backing card & Absorption pad)\without backing card.xlsx')
df2 = pd.read_excel(r'Z:\alex_yves\Experiments_confidential\Sven Thumann\ST002 Flow Rate Comparison (Backing card & Absorption pad)\with backing card2.xlsx')
df3 = pd.read_excel(r'Z:\alex_yves\Experiments_confidential\Sven Thumann\ST002 Flow Rate Comparison (Backing card & Absorption pad)\with absorption pad.xlsx')
df3.loc

#sven_figure_settings.sven_figure_settings()
fig = plt.figure()
plt.tight_layout()

plt.subplot(234)

plt.plot(df1['Position (mm)'], df1['Flow Rate Strip 1(mm/s)'], 'b.', label='Strip 1')
plt.plot(df1['Position (mm)'], df1['Flow Rate Strip 2(mm/s)'], 'r.', label='Strip 2')
plt.plot(df1['Position (mm)'], df1['Flow Rate Strip 3(mm/s)'], 'g.', label='Strip 3')
plt.plot(df1['Position (mm)'], df1['Flow Rate Strip 4(mm/s)'], 'y.', label='Strip 4')
plt.plot(df1['Position (mm)'], df1['Flow Rate Strip 5(mm/s)'], 'm.', label='Strip 5')
plt.plot(df1['Position (mm)'], df1['Flow Rate Strip 6(mm/s)'], 'k.', label='Strip 6')
plt.xlabel('Position (mm)')
plt.ylabel('Flow Rate (mm/s)')
plt.yticks([0,1,2,3,4])


plt.subplot(231)
plt.title('Flow without backing paper')
plt.plot(df1['Time Strip 1 (s)'], df1['Position (mm)'], 'b.', label='Strip 1')
plt.plot(df1['Time Strip 2 (s)'], df1['Position (mm)'], 'r.', label='Strip 2')
plt.plot(df1['Time Strip 3 (s)'], df1['Position (mm)'], 'g.', label='Strip 3')
plt.plot(df1['Time Strip 4 (s)'], df1['Position (mm)'], 'k.', label='Strip 4')
plt.plot(df1['Time Strip 5 (s)'], df1['Position (mm)'], 'm.', label='Strip 5')
plt.plot(df1['Time Strip 6 (s)'], df1['Position (mm)'], 'y.', label='Strip 6')
plt.xlabel('Time (s)')
plt.ylabel('Position (mm)')
plt.legend()


plt.subplot(232)
plt.title('Flow with backing paper')

plt.plot(df2['Time Strip 1 (s)'], df2['Position (mm)'], 'b.', label='Strip 1')
plt.plot(df2['Time Strip 2 (s)'], df2['Position (mm)'], 'r.', label='Strip 2')
plt.plot(df2['Time Strip 3 (s)'], df2['Position (mm)'], 'g.', label='Strip 3')
plt.plot(df2['Time Strip 4 (s)'], df2['Position (mm)'], 'k.', label='Strip 4')
plt.plot(df2['Time Strip 5 (s)'], df2['Position (mm)'], 'm.', label='Strip 5')
plt.plot(df2['Time Strip 6 (s)'], df2['Position (mm)'], 'y.', label='Strip 6')
plt.xlabel('Time (s)')
plt.ylabel('Position (mm)')
plt.legend()

plt.subplot(233)
plt.title('Flow with absorption pad')

plt.plot(df3['Time Strip 7 (s)'], df3['Position (mm)'], 'b.', label='Strip 1')
plt.plot(df3['Time Strip 2 (s)'], df3['Position (mm)'], 'r.', label='Strip 2')
plt.plot(df3['Time Strip 3 (s)'], df3['Position (mm)'], 'g.', label='Strip 3')
plt.plot(df3['Time Strip 4 (s)'], df3['Position (mm)'], 'k.', label='Strip 4')
plt.plot(df3['Time Strip 8 (s)'], df3['Position (mm)'], 'm.', label='Strip 5')
plt.plot(df3['Time Strip 6 (s)'], df3['Position (mm)'], 'y.', label='Strip 6')
plt.xlabel('Time (s)')
plt.ylabel('Position (mm)')
plt.legend()

plt.subplot(235)

plt.plot(df2['Position (mm)'], df2['Flow Rate Strip 1(mm/s)'], 'b.', label='Strip 1')
plt.plot(df2['Position (mm)'], df2['Flow Rate Strip 2(mm/s)'], 'r.', label='Strip 2')
plt.plot(df2['Position (mm)'], df2['Flow Rate Strip 3(mm/s)'], 'g.', label='Strip 3')
plt.plot(df2['Position (mm)'], df2['Flow Rate Strip 4(mm/s)'], 'y.', label='Strip 4')
plt.plot(df2['Position (mm)'], df2['Flow Rate Strip 5(mm/s)'], 'm.', label='Strip 5')
plt.plot(df2['Position (mm)'], df2['Flow Rate Strip 6(mm/s)'], 'k.', label='Strip 6')

plt.ylabel('Flow Rate (mm/s)')
plt.xlabel('Position (mm)')
plt.yticks([0,1,2,3,4])

plt.subplot(236)

plt.plot(df3['Position (mm)'], df3['Flow Rate Strip 7(mm/s)'], 'b.', label='Strip 1')
plt.plot(df3['Position (mm)'], df3['Flow Rate Strip 2(mm/s)'], 'r.', label='Strip 2')
plt.plot(df3['Position (mm)'], df3['Flow Rate Strip 3(mm/s)'], 'g.', label='Strip 3')
plt.plot(df3['Position (mm)'], df3['Flow Rate Strip 4(mm/s)'], 'y.', label='Strip 4')
plt.plot(df3['Position (mm)'], df3['Flow Rate Strip 8(mm/s)'], 'm.', label='Strip 5')
plt.plot(df3['Position (mm)'], df3['Flow Rate Strip 6(mm/s)'], 'k.', label='Strip 6')

plt.ylabel('Flow Rate (mm/s)')
plt.xlabel('Position (mm)')
plt.yticks([0,1,2,3,4])

fig = plt.figure()
plt.tight_layout()

std1=df1['StdDev Time']
ax = fig.add_subplot(231)
plt.title('Mean Flow Rates without backing paper')
error1=ax.errorbar(df1['Mean Time'], df1['Position (mm)'], xerr=std1, color="blue")
plt.xlabel('Time (s)')
plt.ylabel('Position (mm)')
plt.legend()

std2=df2['StdDev Time']
ax = fig.add_subplot(232)
plt.title('Mean Flow Rates with backing paper')
error2=ax.errorbar(df2['Mean Time'], df2['Position (mm)'], xerr=std2, color="red")
plt.xlabel('Time (s)')
plt.ylabel('Position (mm)')
plt.legend()

std3=df3['StdDev Time']
ax = fig.add_subplot(233)
plt.title('Mean Flow Rates with absorption pad')
error3=ax.errorbar(df3['Mean Time'], df3['Position (mm)'], xerr=std3, color="green")
plt.xlabel('Time (s)')
plt.ylabel('Position (mm)')
plt.legend()

std4=df1['StdDev Flow Rate']
ax = fig.add_subplot(234)
error4=ax.errorbar(df1['Position (mm)'], df1['Mean Flow Rate'], yerr=std4, color="blue")
plt.ylabel('Flow Rate (mm/s)')
plt.xlabel('Position (mm)')
plt.legend()

std5=df2['StdDev Flow Rate']
ax = fig.add_subplot(235)
error5=ax.errorbar(df2['Position (mm)'], df2['Mean Flow Rate'], yerr=std5, color="red")
plt.ylabel('Flow Rate (mm/s)')
plt.xlabel('Position (mm)')
plt.legend()

std6=df3['StdDev Flow Rate']
ax = fig.add_subplot(236)
error6=ax.errorbar(df3['Position (mm)'], df3['Mean Flow Rate'], yerr=std6, color="green")
plt.ylabel('Flow Rate (mm/s)')
plt.xlabel('Position (mm)')
plt.legend()

fig = plt.figure()
plt.tight_layout()
plt.subplot(231)
plt.title('Mean Flow Rates without backing paper')
f1=lambda x,a: 0.5*a*x**0.5
popt,conv = scipy.optimize.curve_fit(f1,df1['Mean Time'],df1['Position (mm)'])
plt.plot(df1['Mean Time'], df1['Position (mm)'])
plt.plot(df1['Mean Time'], f1(df1['Mean Time'], popt[0]), label = 'Fitted Curve')
plt.xlabel('Time (s)')
plt.ylabel('Position (mm)')

plt.subplot(232)
plt.title('Mean Flow Rates with backing paper')
popt,conv = scipy.optimize.curve_fit(f1,df2['Mean Time'],df2['Position (mm)'])
plt.plot(df2['Mean Time'], df2['Position (mm)'])
plt.plot(df2['Mean Time'], f1(df2['Mean Time'], popt[0]), label = 'Fitted Curve')
plt.xlabel('Time (s)')
plt.ylabel('Position (mm)')

plt.subplot(233)
plt.title('Mean Flow Rates with absorption pad')
popt,conv = scipy.optimize.curve_fit(f1,df3['Mean Time'],df3['Position (mm)'])
plt.plot(df3['Mean Time'], df3['Position (mm)'])
plt.plot(df3['Mean Time'], f1(df3['Mean Time'], popt[0]), label = 'Fitted Curve')
plt.xlabel('Time (s)')
plt.ylabel('Position (mm)')
a=popt[0]
print(a)
plt.subplot(234)
f2=lambda x,a: 0.5*a**2/x
popt,conv = scipy.optimize.curve_fit(f2,df1['Position (mm)'],df1['Mean Flow Rate'])
plt.plot(df1['Position (mm)'], df1['Mean Flow Rate'])
plt.plot(df1['Position (mm)'], f2(df1['Position (mm)'], popt[0]), label = 'Fitted Curve')
plt.ylabel('Flow Rate (mm/s)')
plt.xlabel('Position (mm)')
plt.legend()
plt.yticks([0,1,2,3])


plt.subplot(235)
popt,conv = scipy.optimize.curve_fit(f2,df2['Position (mm)'],df2['Mean Flow Rate'])
plt.plot(df2['Position (mm)'], df2['Mean Flow Rate'])
plt.plot(df2['Position (mm)'], f2(df2['Position (mm)'], popt[0]), label = 'Fitted Curve')
plt.ylabel('Flow Rate (mm/s)')
plt.xlabel('Position (mm)')
plt.legend()
plt.yticks([0,1,2,3])

plt.subplot(236)
popt,conv = scipy.optimize.curve_fit(f2,df3['Position (mm)'],df3['Mean Flow Rate'])
plt.plot(df3['Position (mm)'], df3['Mean Flow Rate'])
plt.plot(df3['Position (mm)'], f2(df3['Position (mm)'], popt[0]), label = 'Fitted Curve')
plt.ylabel('Flow Rate (mm/s)')
plt.xlabel('Position (mm)')
plt.legend()
plt.yticks([0,1,2,3])

plt.show()


exit()