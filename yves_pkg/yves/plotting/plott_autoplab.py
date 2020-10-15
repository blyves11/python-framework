from auxilliaries.plotting_library import standard_figure_settings
from data_analysis.plot_cv_data import plot_multiple_curves


standard_figure_settings()
# 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB005 (Carbon electrode)\Strip 14\\',
# 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB005 (Carbon electrode)\Strip 15\\',
directory = ['Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB044\Electrode 6\\'
             # 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB042\\Strip 11\\',
             # 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB042\\Strip 12\\',
             # 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB042\\Strip 13\\',
             # 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB042\\Strip 14\\',
             # 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB042\\Strip 15\\']
# 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB026 (Tafel anlysis ITO)\Electrode 7\\']
# 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB026 (Tafel anlysis ITO)\Electrode 3\\',
# 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB026 (Tafel anlysis ITO)\Electrode 3\\'
             ]


fname = ['measurement1(3)'
#          'Strip 11(3)',
#          'Strip 12(3)',
#          'Strip 13(3)',
#          'Strip 14(3)',
#          'Strip 15(3)'
         # 'CV_6_20mM_0.5Vs(1)'
         # 'CV_7_20mM_0.5Vs(1)',
         # 'CV_8_20mM_0.5Vs(1)',
         ]
# #
# #
plot_multiple_curves(directory, fname, label=['10','11','12','13','14','15']) #,'7','8'])
# #