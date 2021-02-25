import serial# packet for serial communication
import time
import matplotlib.pyplot as plt#package for plotting the data
import numpy as np#package for the datatype for plotting the data


arduino = serial.Serial(port='COM5', baudrate=115200, timeout=.1)#initialising the communication


def write_j(x):#function for sending data to the arduino
    arduino.write(bytes(x, 'utf-8'))


def read():#function for reciving data from the arduino
    data = arduino.readline()
    return data


i = 0
value_str = "0"
value = 0
end = 1
DAC0 = []
Probe = []
case_j = []
x_prescan = []
y_prescan = []
x_measurement = []
y_measurement = []
x_afterscan = []
y_afterscan = []
measurment_resistor = []
difference = []
iteration = 1
#C:\Users\jeba4\Desktop\Files\Log.txt

while end:
    if (arduino.in_waiting != 0):#waiting for data

        value = read();#reciving data
        value_str = value.decode('utf-8', 'replace');#value str is decoded recived value

        if value_str != "232\r\n":#checking for ready to recive str
            print(value_str)

        else:
            num = input()#sending start signal
            write_j(num)


        if (value_str[0] == "@"):#checking for data sign
            Datafile = open("Data.txt","a")
            value_str = value_str.strip('\n\r@ ')
            Datafile.write(value_str)
            Datafile.write("\n")
            DAC0.append(value_str.split(", ")[0])
            Probe.append(value_str.split(", ")[1])
            case_j.append(value_str.split(", ")[2])
            measurment_resistor.append(value_str.split(", ")[3])
        if (value_str[0] == "?"):#checking for end sign
            print("END")
            end = 0
        if (value_str[0] == "%"):#checking for end sign
            logfile = open("Log.txt", "a")
            if (iteration == 1):
                logfile.write("Measuring Resistor[kOhm]")
            if (iteration == 2):
                logfile.write("Middle Voltage (Offset to 0)[mV]")
            if (iteration == 3):
                logfile.write("Maximal Voltage[mV]")
            if (iteration == 4):
                logfile.write("Minimal Voltage[mV]")
            if (iteration == 5):
                logfile.write("Pause Duration 1 [mS]")
            if (iteration == 6):
                logfile.write("Pause Duration 2 [mS]")
            if (iteration == 7):
                logfile.write("Measurment Freq. [Hz]")
            if (iteration == 8):
                logfile.write("Speed [mv/s]")
            iteration = iteration + 1
            value_str = value_str.strip('\n\r@%')
            logfile.write(value_str)
            logfile.write("\n")
        if (value_str[0] == "&"):  # checking for end sign
            iteration = 1
            logfile.close()


# convert to np int arrays \|/
xp = np.array(DAC0, dtype=int)
yp = np.array(Probe, dtype=float)
case_k = np.array(case_j, dtype=int)
difference = np.subtract(xp, yp)

for x in range(len((case_k))):#append seperate stages of meashurment to the variables
    if (case_k[x] == 0):
        x_prescan.append(DAC0[x])
        y_prescan.append(yp[x])
    if (case_k[x] == 4):
        x_measurement.append(DAC0[x])
        y_measurement.append(yp[x])
    if (case_k[x] == 6):
        x_afterscan.append(DAC0[x])
        y_afterscan.append(yp[x])
# convert to np int arrays \|/
x_prescannp = np.array(x_prescan, dtype=int)
y_prescannp = np.array(y_prescan, dtype=float)

x_measurementnp = np.array(x_measurement, dtype=int)
y_measurementnp = np.array(y_measurement, dtype=float)

x_afterscannp = np.array(x_afterscan, dtype=int)
y_afterscannp = np.array(y_afterscan, dtype=float)

# create a figure and axis
fig, ax = plt.subplots(3, 2)

# scatter the sepal_length against the sepal_width
ax[0, 0].scatter(xp, yp, )
ax[1, 0].scatter(x_prescannp, y_prescannp, )
ax[1, 1].scatter(x_measurementnp, y_measurementnp, )
ax[0, 1].scatter(x_afterscannp, y_afterscannp, )
ax[2, 1].scatter(xp, difference)
# set a title and labels
ax[0, 0].set_title('Full Cycle')
ax[0, 0].set_ylabel('Analog In[mV]')
ax[0, 0].set_xlabel('Analog Out[mV]')

ax[1, 0].set_title('Prescan')
ax[1, 0].set_ylabel('Analog In[nA]')
ax[1, 0].set_xlabel('Analog Out[mV]')

ax[1, 1].set_title('Measurment')
ax[1, 1].set_ylabel('Analog In[nA]')
ax[1, 1].set_xlabel('Analog Out[mv]')

ax[0, 1].set_title('Afterscan')
ax[0, 1].set_ylabel('Analog In[nA]')
ax[0, 1].set_xlabel('Analog Out[mV]')

ax[2, 1].set_title('Offset (calibration)')
ax[2, 1].set_ylabel('')
ax[2, 1].set_xlabel('')
plt.show()# show the plot on screen