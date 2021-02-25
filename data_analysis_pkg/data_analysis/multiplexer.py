import os
import shutil
import numpy as np
import re



    # #directory = r'Z:\alex_yves\Experiments\Yves Blickenstorfer\YB062\Original file names\Electrode' + str(j) + '\\'
    # #directory = r'Z:\alex_yves\Experiments\Yves Blickenstorfer\YB062\Original file names\Electrode3_2\\'
    # directory = r'Z:\alex_yves\Experiments\Yves Blickenstorfer\YB062\Original file names\Electrode 7-12\\'
    #
    # nr_cells = 6
    # nr_repetitions = 3
    # nr_measurements_per_experiment = 4
    # number_of_files = nr_cells * nr_repetitions * nr_measurements_per_experiment
    # print(number_of_files)

def reallocate_multiplexer(directory, nr_cells, nr_measurements_per_experiment):

    for i in range(nr_cells):
        if not os.path.exists(directory + "Cell_{}".format(i + 1)):
            os.mkdir(directory+"Cell_{}".format(i + 1))
    #for j in range(nr_repetitions):
         #if not os.path.exists(directory + "Run_{}".format(j + 1)):
             #os.mkdir(directory+"Run_{}".format(j + 1))



    for f in os.listdir(directory):

        if "Cell" in f:
            continue
        else:
            print(f)
            start = f.find('(') + len('(')
            end = f.find(')')
            try:
                index = int(f[start:end])
            except ValueError:
                index = 0


            index_cell = (index // nr_measurements_per_experiment) % nr_cells + 1
            index_measurement = index % nr_measurements_per_experiment
            index_run = index // (nr_measurements_per_experiment * nr_cells) +1

            print(index)
            print(index_cell)
            print(index_run)
            print(index_measurement)


            if index_measurement == 0:
                s_index_measurement = ''
            else:
                s_index_measurement = '(' + str(index_measurement) + ')'

            shutil.copy(directory + f, directory+'Cell_' + str(index_cell) +
                        '\\run' + str(index_run) + s_index_measurement + '.txt')
            #shutil.copy(directory + f, directory+'Run_' + str(index_run) +
                         #'\\cell' + str(index_cell) + s_index_measurement + '.txt')


if __name__ == '__main__':
    directory = r'Z:\alex_yves\Experiments_confidential\Sven Thumann\ST012\Run 22\\'
    nr_cells = 1
    nr_repetitions = 30
    nr_measurements_per_experiment = 4


    reallocate_multiplexer(directory, nr_cells, nr_measurements_per_experiment)