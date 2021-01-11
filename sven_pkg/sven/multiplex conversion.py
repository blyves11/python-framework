import os
import shutil

directory = r'X:\alex_yves\Experiments\Sven Thumann\test\Run 2\\'

nr_cells = 4
start_nr = 3

for i in range(nr_cells):
    if not os.path.exists(directory + "cell_{}".format(i + 1)):
       os.mkdir(directory+"cell_{}".format(i + 1))
    if not os.path.exists(directory + "remains"):
       os.mkdir(directory + "remains")

current_nr = start_nr
cell_counter = 1

for f in os.listdir(directory):
    print(f)
    if "remains" in f or "cell" in f:
        continue
    if "({})".format(current_nr) in f:
        shutil.move(directory + f, directory+"cell_{}/{}".format(cell_counter, f))
        cell_counter = cell_counter % nr_cells + 1
        current_nr += 5
    else:
        shutil.move(directory + f, directory + "remains/{}".format(cell_counter, f))