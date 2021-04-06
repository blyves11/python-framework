from sven_pkg.sven.multiplexer import reallocate_multiplexer

directory = r'Z:\alex_yves\Experiments\Yves Blickenstorfer\YB064\\Test\\'

nr_cells = 12
nr_measurements_per_experiment = 5
nr_runs = 5


reallocate_multiplexer(directory,nr_cells=nr_cells ,nr_measurements_per_experiment=nr_measurements_per_experiment)