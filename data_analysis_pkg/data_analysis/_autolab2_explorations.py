import sys
import matplotlib.pyplot as plt
import matplotlib
import numpy as np
from pathlib import Path
from scipy.optimize import curve_fit
from .objectives import *


# =============================================================================
# Helper Functions Exploration
# =============================================================================

def _f123_fit(stest, x,y,enable_bounds, initial_guess, fix_peak, vcmin_pp, vcmax):
    """
    Helper function for fit exploration
    """

    bounds = (-np.inf,np.inf)
    if enable_bounds:
        # Does not work pretty good!
        bounds = ((-np.inf, -np.inf, -np.inf, -np.inf, -np.inf,   0, -0.1),
                      ( np.inf,  np.inf,    1e-5,  np.inf,  np.inf, 0.3, 0.4))
    p0 = None
    if initial_guess:
        #Initial guess for mu and sigma
        #f123(((x), a, b, c, d, e, sigma, mu)
        p0 =  (1e-6,  1e-6, 1e-6, 5, 1e-6, 0.1, vcmax)
        if fix_peak:
            #f123(((x), a, b, c, d, sigma, mu)
            p0 =  (1e-6,  1e-6, 1e-6,5,0.1)

    if not fix_peak:
        popt_obj, pcov = curve_fit(f123, x, y, maxfev=5000000, p0=p0, bounds =bounds)
        a, b, c, d, e, sigma, mu = popt_obj
        # print('{}: a={}, b = {}, c = {}, d = {}, e={}, sigma={}, mu={}'.format(label, *popt_obj))

    else:
        fixed_mu = stest.v_current_max
        icmax = stest.i_current_max
        popt_obj, pcov = curve_fit(lambda x, a, b, c, d, sigma: f123(x, a=a, b=b, c = c, d = d, e = (icmax-(a+b*fixed_mu) - f3(fixed_mu,c = c, d=d))*sqrt_2pi*sigma, sigma=sigma, mu = fixed_mu), x, y, maxfev=50000, p0 = p0)
        a, b, c, d, sigma = popt_obj
        e = (icmax-(a+b*fixed_mu) - f3(fixed_mu,c = c, d=d))*sqrt_2pi*sigma
        mu = fixed_mu

    params = {
        'algorithm': 'f123',
        'a': a,
        'b': b,
        'c': c,
        'd': d,
        'e': e,
        'sigma': sigma,
        'mu': mu
        }
    return params, pcov


def _f12_fit(stest, x,y,enable_bounds, initial_guess, fix_peak, vcmin_pp, vcmax):
    """
    Helper function for fit exploration
    """
    bounds = (-np.inf,np.inf)
    if enable_bounds:
        bounds = ((-np.inf, 0, -np.inf, 0, 0),( np.inf,  np.inf, np.inf,  1, 1))
    p0 = None
    if initial_guess:
        p0 = ( 1e-6,  1e-6, 1e-6,  (vcmin_pp-vcmax)/3, vcmax)

    if not fix_peak:
        popt_obj, pcov = curve_fit(lambda x,a,b,e,sigma,mu: f12(x, a=a,b=b, c = 0, d = 0, e=e, sigma=sigma, mu=mu), x, y, maxfev=50000, p0 = p0, bounds=bounds)
        a,b,e,sigma,mu = popt_obj
        c=d=0
    else:
        fixed_mu = stest.v_current_max
        icmax = stest.i_current_max
        popt_obj, pcov = curve_fit(lambda x, a, b, sigma: f12(x, a=a, b=b, e = (icmax-(a+b*fixed_mu))*sqrt_2pi*sigma, sigma=sigma, mu = fixed_mu), x, y, maxfev=50000, p0 = ( 1e-6,  1e-6,  vcmin_pp-vcmax), bounds = bounds)
        a,b,sigma = popt_obj
        e = (icmax-(a+b*fixed_mu))*sqrt_2pi*sigma
        mu = fixed_mu
        c=d=0

    params = {
        'algorithm': 'f12',
        'a': a,
        'b': b,
        'c': c,
        'd': d,
        'e': e,
        'sigma': sigma,
        'mu': mu
        }
    return params, pcov


def _f23_fit(stest, x,y,enable_bounds, initial_guess, fix_peak, vcmin_pp, vcmax):
    """
    Helper function for fit exploration
    """
    bounds = (-np.inf,np.inf)
    if enable_bounds:
        bounds = ((-np.inf, -np.inf, 0, 0, -np.inf,  -np.inf),( np.inf,  np.inf,   np.inf,  np.inf,  np.inf,  np.inf))

    p0 = None
    if initial_guess:
        p0 = ( 0, 1e-6,  5, 1e-6,  (vcmin_pp-vcmax)/3, vcmax)

    if not fix_peak:
        popt_obj, pcov = curve_fit(lambda x, a, c, d, e, sigma, mu: f123(x, a=a, b=0, c=c, d=d, e=e, sigma=sigma, mu=mu), x, y, maxfev=50000, p0 = p0, bounds = bounds)
        a, c,d,e,sigma,mu = popt_obj
        b = 0

    else:
        fixed_mu = stest.v_current_max
        icmax = stest.i_current_max
        popt_obj, pcov = curve_fit(lambda x, a, c, d, sigma: f123(x, a=a, b=0, c=c,d=d, e = (icmax-f3_a(fixed_mu,a=a,c=c,d=d))*sqrt_2pi*sigma, sigma=sigma, mu = fixed_mu), x, y, maxfev=50000, p0 = (0, 1e-6,  5,  vcmin_pp-vcmax))
        a,c,d,sigma = popt_obj
        e = (icmax-f3_a(fixed_mu,a=a,c=c,d=d))*sqrt_2pi*sigma
        mu = fixed_mu
        b = 0

    params = {
        'algorithm': 'f23',
        'a': a,
        'b': b,
        'c': c,
        'd': d,
        'e': e,
        'sigma': sigma,
        'mu': mu
        }
    return params, pcov

# =============================================================================
#     Data Exploration Functions
# =============================================================================

def exploration_prescan_measurement_overlap(self, save_dir = '', show_figure = False):
    """
    Creates a plot where the prescan and measurement is overlapping.

    :param save_dir: path where plots are stored (Defalt: empty string -> use directory of data)
    :type save_dir: string
    :param show_figure: wheter plot is shown or not (Default = False)
    :type show_figure: Boolean
    """
    for idx, stest in self.dataFrame.iterrows():
        sys.stdout.write('\rExecute plot_prescan_measurement_overlap {}/{}'.format(idx+1,self.dataFrame.shape[0]))
        label = stest.label
        save_name = label + 'prescan_measm_overlap'
        save_directory = (save_dir if save_dir != '' else stest['directory'])
        fig = plt.figure()

        ps_current_name = 'prescan_up_current'
        ps_potential_name = 'prescan_up_potential'
        ps_current = stest[ps_current_name]
        ps_potential = stest[ps_potential_name]

        measm_current_name = 'measurement_up_current'
        measm_potential_name = 'measurement_up_potential'
        measm_current = stest[measm_current_name][stest[measm_potential_name] > 0 ]
        measm_potential = stest[measm_potential_name][stest[measm_potential_name] > 0 ]

        #plot only potential > 0

        plt.plot(measm_potential, measm_current, label = 'measurement')
        plt.plot(ps_potential, ps_current, label = 'prescan')

        plt.title(stest['label'])
        plt.xlabel('Potential [V]')
        plt.ylabel('Current [A]')
        plt.legend()
        fig.savefig(
            save_directory +'_' + save_name + '.png',
            format='png', dpi=300)
        if show_figure:
            plt.show()
        plt.close()
    sys.stdout.write('\n')


def exploration_find_peak(self, cutoff = 0.8, save_dir = None):
    """
    Same as finds_peak function but with implemented plotting for exploration
    """
    df = self.dataFrame
    for idx, stest in df.iterrows():
        sys.stdout.write('\rExecute exploration_find_max_V2 {}/{}'.format(idx+1, df.shape[0]))

        current = stest['measurement_up_current']
        potential = stest['measurement_up_potential']

        fig, ax = plt.subplots(2)
        fig.suptitle(stest.label)
        ax[0].plot(potential, current)
        stest_cutoff = cutoff
        n_adjust = 0

        #Redefine stest_cutoff as long as current peak is not in range (±50mV).
        while True:
            current_in_range = current[(potential > -0.2) & (potential < stest_cutoff)]
            potential_in_range = potential[(potential > -0.2) & (potential < stest_cutoff)]
            if len(potential_in_range)> 10:
                #check if max current is close the stest_cutoff
                arg_max_current = current_in_range.argmax()
                potential_max_current = potential_in_range[current_in_range.argmax()]
                if potential_max_current+0.05> stest_cutoff:

                    ax[0].axvline(x = potential_max_current, color = 'red')
                    stest_cutoff -= 0.05
                    n_adjust += 1

                else:
                    df.loc[idx, 'i_current_max'] = current_in_range.max()
                    df.loc[idx, 'v_current_max'] = potential_max_current
                    df.loc[idx, 'n_cutoff_adjusts'] = n_adjust

                    #Find the minimal current post peak
                    current_post_peak = current_in_range[potential_in_range > potential_max_current]
                    potential_post_peak = potential_in_range[potential_in_range > potential_max_current]
                    potential_min_current_pp = potential_post_peak[current_post_peak.argmin()]
                    df.loc[idx, 'v_current_min_pp'] = potential_min_current_pp

                    ax[0].axvline(x = potential_in_range[current_in_range.argmax()], color = 'green')
                    ax[0].axvline(x = potential_min_current_pp, color = 'violet')

                    ax[1].plot(potential_in_range, current_in_range)
                    ax[1].set_xlim(potential_max_current - 2*(potential_min_current_pp-potential_max_current),potential_min_current_pp +0.1 )
                    ax[1].axvline(x = potential_in_range[current_in_range.argmax()], color = 'green')
                    ax[1].axvline(x = potential_min_current_pp, color = 'violet')

                    break;
            else:
                #Define what should we do if no peak is found
                df.loc[idx, 'i_current_max'] = -1
                df.loc[idx, 'v_current_max'] = -1
                df.loc[idx, 'v_current_min_pp'] = -1
                df.loc[idx, 'n_cutoff_adjusts'] = n_adjust
                print('No peak found for {}'.format(stest.label))

                break;

        if save_dir is None:
            save_dir = stest.directory 
        save_dir_final = save_dir + 'Find_Peak/'
        Path(save_dir_final).mkdir(parents=True, exist_ok=True)
        fig.savefig(save_dir_final + stest.label + 'find_peak' + '.png', dpi=600, format='png')
        #plt.show()
        plt.close()

    return df.i_current_max.values


def exploration_fit(self, objective: str, fix_peak = False, initial_guess = True, limit_range = False, enable_bounds = False, create_figures = False, show_residuals = False, save_dir = None):
    """
     Fit Exploration Function.

    Parameters
    ----------
    obj : string
        Fit Feature: What fit objective to use. Either [f12, f23, f123].
    fix_peak : boolean, optional
        Fit Feature: Fix the fit to the signal peak. The default is False.
    initial_guess : Boolean, optional
        Fit Feature: Pass Initial Guess values to the fit. The default is True.
    limit_range : Boolean, optional
        Fit Feature: Fit range will be limited to (vcmax ± 1.5*(vcmin_pp-vcmax)) if True.  The default is False.
    enable_bounds : Boolean, optional
        Fit Feature: (Does not work pretty good). Enable boundries for the fit parameters if True. The default is False.
    create_figures : boolean, optional
        Create a figure of the fit if True. The default is True.
    show_residuals : Boolean, optional
        Figure Feature: Show rediduals if True. The default is False.
    save_dir : string, optional
        The figure will be stored here. The default is None.

    Returns
    -------
    None.

    """
    df = self.dataFrame

    for idx, stest in df.iterrows():
        sys.stdout.write('\rExecute exploration_fit_algorithm ' +objective +' {}/{}'.format(idx+1,df.shape[0]))

        directory  =  stest.directory
        label = stest.label
        feat_string = '_limR'*limit_range + '_iniG'*initial_guess + '_fixP'*fix_peak + '_enaB'*enable_bounds + '_sRes'*show_residuals
        if stest.v_current_max == -1:
            print('No Peak found for {}'.format(label))
            continue
        objectives = {
            'f123': _f123_fit,
            'f12': _f12_fit,
            'f23': _f23_fit}

        current = stest.measurement_up_current
        potential = stest.measurement_up_potential

        #Limit range of interest by using find_peak function
        vcmax = stest.v_current_max
        vcmin_pp = stest.v_current_min_pp
        icmax = stest.i_current_max

        #Range for overview and fit
        pot_range_min_fit = max(-0.2, vcmax - 1.5*(vcmin_pp-vcmax))
        pot_range_max_fit = vcmax + 1.5*(vcmin_pp-vcmax)
        #Full range
        pot_range_min = -0.2
        pot_range_max = 0.8

        x_fit_range = potential[(potential>pot_range_min) & (potential < pot_range_max)]
        y_fit_range = current[(potential>pot_range_min) & (potential < pot_range_max)]

        if limit_range:

            x_fit_range = potential[(potential>pot_range_min_fit) & (potential < pot_range_max_fit)]
            y_fit_range = current[(potential>pot_range_min_fit) & (potential < pot_range_max_fit)]

        try:
            params, _ = objectives[objective](stest, x_fit_range, y_fit_range ,enable_bounds, initial_guess, fix_peak, vcmin_pp, vcmax)
            params['algorithm'] = objective + feat_string
            obj, a,b,c,d,e,sigma,mu = params.values()

            if create_figures:

                fig, axs = plt.subplots(2)
                fig.suptitle(label + obj + feat_string)

                #Full range is plotted on top
                x = potential[(potential>pot_range_min) & (potential < pot_range_max)]
                y = current[(potential>pot_range_min) & (potential < pot_range_max)]
                # calculate the fit line
                y_total_fit = f123(x, a,b,c,d,e,sigma,mu)
                y_linear = f1(x, a,b,c,d,e,sigma,mu)
                y_gauss = f2(x, a,b,c,d,e,sigma,mu)
                y_exp = f3(x, a,b,c,d,e,sigma,mu)

                axs[0].plot(x, y,'-', label = 'data')
                axs[0].plot(x, y_total_fit, '--', color='red', label = 'f123')
                if True:
                    axs[0].plot(x, y_linear, '--', label = 'f1')
                if True:
                    axs[0].plot(x, y_gauss, '--', label = 'f2')
                if True:
                    axs[0].plot(x, y_exp, '--', label = 'f3')

                axs[0].grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
                axs[0].set_xlabel('potential [V]')
                axs[0].set_ylabel('current [A]')
                axs[0].legend(fontsize = 'xx-small')

                axs[0].axvline(vcmax, color = 'green', linestyle = '--', linewidth=0.3)
                axs[0].axvline(vcmin_pp, color = 'violet', linestyle = '--',linewidth=0.3)
                axs[0].axvline(pot_range_min_fit, color = 'gray', linestyle = '--', linewidth = 0.3)
                axs[0].axvline(pot_range_max_fit, color = 'gray', linestyle = '--', linewidth = 0.3)

                axs[0].axvline(x_fit_range.min(), color = 'red', linewidth = 0.5)
                axs[0].axvline(x_fit_range.max(), color = 'red', linewidth = 0.5)


                if show_residuals:
                    res = (y_total_fit-y)
                    axs[1].plot(x, res, label = 'residuals f123 - data')
                    axs[1].set_xlabel('potential [V]')
                    axs[1].axhline(0, linestyle = '--',c='gray', linewidth = 0.2)
                    axs[1].set_ylabel('residuals in [A]')
                    # axs[1].set_ylim([max(abs(res)), -max(abs(res))])
                else:
                    #Plot Overview
                    x = potential[(potential>pot_range_min_fit) & (potential < pot_range_max_fit)]
                    y = current[(potential>pot_range_min_fit) & (potential < pot_range_max_fit)]
                    # calculate the fit line
                    y_total_fit = f123(x, a,b,c,d,e,sigma,mu)
                    y_linear = f1(x, a,b,c,d,e,sigma,mu)
                    y_gauss = f2(x, a,b,c,d,e,sigma,mu)
                    y_exp = f3(x, a,b,c,d,e,sigma,mu)

                    axs[1].plot(x, y, '-', label = 'data')
                    axs[1].plot(x, y_total_fit, '--', color='red', label = obj)
                    if True:
                        axs[1].plot(x, y_linear, '--', label = 'f1')
                    if True:
                        axs[1].plot(x, y_gauss, '--', label = 'f2')
                    if True:
                        axs[1].plot(x, y_exp, '--', label = 'f3')

                    axs[1].grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
                    axs[1].set_xlabel('potential [V]')
                    axs[1].set_ylabel('current [A]')
                    axs[1].legend(fontsize = 'xx-small')
                    axs[1].set_ylim(min(min(y),0), icmax*1.1)


                if save_dir is None:
                    save_dir = directory
                    label = ''

                save_dir_final = save_dir + obj + '/' + obj +'/'
                Path(save_dir_final).mkdir(parents=True, exist_ok=True)
                fig.savefig(save_dir_final + label + obj + '.png', dpi=600, format='png')
                #plt.show()
                plt.close()

        except Exception as e:
            sys.stdout.write('\n {} Failed \n'.format(label))
            print(e)
            params = None
            obj = objective
            
        #Store params in df
        df.loc[idx, obj + '_params'] = [params]
    sys.stdout.write('\n')



def exploration_baselining(self):
    pass
    
    
    
    
def exploration_readoutv2_classifier(self, pot_lower_bound = -0.4, pot_upper_bound = 0):
    """
    Classifies each measurement in dataframe. 

    Returns
    -------
    None.

    """
    df = self.dataFrame

    for idx, stest in df.iterrows():
        sys.stdout.write('\rExecute exploration_fit_algorithm ' +objective +' {}/{}'.format(idx+1,df.shape[0]))

        directory  =  stest.directory
        label = stest.label
        
        
    
    
    
def exploration_readoutv2_integrate(self, pot_lower_bound = -0.4, pot_upper_bound = 0):
    """
    Calculates the are beneath the curve in a certain region

    Returns
    -------
    None.

    """
    df = self.dataFrame

    for idx, stest in df.iterrows():
        sys.stdout.write('\rExecute exploration_readoutv2_integrate {}/{}'.format(idx+1,df.shape[0]))

        directory  =  stest.directory
        label = stest.label
        concentration = stest.concentration
        
    
        current = stest.measurement_up_current
        potential = stest.measurement_up_potential


        x_fit_range = potential[(potential>pot_lower_bound) & (potential < pot_upper_bound)]
        y_fit_range = current[(potential>pot_lower_bound) & (potential < pot_upper_bound)]
        
        sum_i = (y_fit_range).sum()

        df.loc[idx, 'v2_integral'] = abs(sum_i)
    
    fig, ax = plt.subplots(1)
    ax.set_xlabel('concentration')
    ax.set_ylabel('v2_integral')
    ax.scatter(df.concentration.values, df.v2_integral.values)
    fig.show()
    
    
    
    
    
        
def exploration_readoutv2_integrate(self, pot_lower_bound = -0.4, pot_upper_bound = 0, save_dir = None):
    """
    Calculates the are beneath the curve in a certain region

    Returns
    -------
    None.

    """
    df = self.dataFrame
    
    fig, ax = plt.subplots(1)
    ax.set_xlabel('concentration')
    ax.set_ylabel('v2_integral')
    markers = list(matplotlib.lines.Line2D.markers.keys())
    color = None
    c_max = 0
    c_true = 0
    for idx, stest in df.iterrows():
        sys.stdout.write('\rExecute exploration_readoutv2_integrate {}/{}'.format(idx+1,df.shape[0]))

        directory  =  stest.directory
        label = stest.label
        concentration = stest.concentration
        
    
        current = stest.measurement_up_current
        potential = stest.measurement_up_potential


        x_fit_range = potential[(potential>pot_lower_bound) & (potential < pot_upper_bound)]
        y_fit_range = current[(potential>pot_lower_bound) & (potential < pot_upper_bound)]
        
        sum_i = (y_fit_range).sum()
        val = abs(sum_i)
        df.loc[idx, 'v2_integral'] = val
        color_list = matplotlib.rcParams['axes.prop_cycle'].by_key()['color']
        color_index = self.dataFrame[(self.dataFrame.concentration == stest.concentration)].index.min() 
        if color_index > c_max:
            if color_index == c_true:
                color_index = c_max
            else:
                c_true = color_index
                color_index = c_max + 1
                c_max = c_max + 1
        ax.scatter(stest.concentration, val, marker = markers.pop(0), color = color_list[color_index])
        
    if save_dir is not None:
        fig.savefig(save_dir + '_expl_redoutV2_integration.png', format = 'png', dpi = 300)
    fig.show()
    


def f_linear(x,a,b):
    return a*x + b

def exploration_readoutv2_linear_reg(self, pot_lower_bound = -0.1, pot_upper_bound = 0):
    """
    Fit a linear curve in potential range and classify by a slope.

    Returns
    -------
    None.

    """
    df = self.dataFrame

    for idx, stest in df.iterrows():
        sys.stdout.write('\rExecute exploration_readoutv2_linear_reg {}/{}'.format(idx+1,df.shape[0]))

        directory  =  stest.directory
        label = stest.label
        concentration = stest.concentration
        
    
        current = stest.measurement_up_current
        potential = stest.measurement_up_potential

        
        x_fit_range = potential[(potential>pot_lower_bound) & (potential < pot_upper_bound)]
        y_fit_range = current[(potential>pot_lower_bound) & (potential < pot_upper_bound)]
        
        params, _ = curve_fit(f_linear, x_fit_range, y_fit_range)
        a,b = params

        df.loc[idx, 'v2_linear_reg'] = b
    
    fig, ax = plt.subplots(1)
    ax.set_xlabel('concentration')
    ax.set_ylabel('v2_linear_reg')
    ax.scatter(df.concentration.values, df['v2_linear_reg'].values)
    fig.show()
    
    
    
    
    
    
    