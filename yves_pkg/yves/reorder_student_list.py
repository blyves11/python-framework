import csv
import numpy as np
directory = 'C:\\Users\\blyve\Dropbox\Apps\Overleaf\Exam_Biosensors2021_draft\\'
data = np.loadtxt(directory + 'student_list_wrong_format.csv',dtype=str,skiprows=1, delimiter = ',')


with open(directory + 'full_list_students.txt', 'w', newline='') as csvfile:
    for i in range(np.shape(data)[0]):
        writer = csv.writer(csvfile)
        writer.writerow([data[i][1]])
        writer.writerow([data[i][0]])
        writer.writerow([data[i][2]])
        writer.writerow('')


csvfile.close()