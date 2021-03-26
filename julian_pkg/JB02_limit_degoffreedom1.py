#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JB03 (Limit Degrees of Freedom)
Limiting degree of freedom 
@athor: juli
"""
import os, sys
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.optimize import curve_fit

from auxilliaries.plotting_library import standard_figure_settings
from data_analysis_pkg.data_analysis.autolab2_class.autolab2 import Autolab_Measurement

from IPython import get_ipython
get_ipython().run_line_magic('matplotlib', 'inline')

path_to_measurements = "/Users/juli/Desktop/BachelorarbeitLBB/localData/testMeasurements/"
save_folder_dir = '/Users/juli/Desktop/BachelorarbeitLBB/localData/JB02 (Decrease DoF)/Plots/'

#Set the concentration folder
folder_prefix  = 'OD'
od_concentrations = ['01']


standard_figure_settings()



# ==================================== =========================================
# Fit Functions
# =============================================================================
sqrt_2pi = np.sqrt(2*np.pi)
def f1(x, a=None, b=None, c=None, d=None, e=None, sigma=None, mu=None):
    """linear"""
    return (a + b*x)

def f2(x, a=None, b=None, c=None, d=None, e=None, sigma=None, mu=None):
    """gaussian"""
    return (e / sigma / sqrt_2pi) * np.exp(-((x - mu) / sigma) ** 2 / 2)

def f3(x, a=None, b=None, c=None, d=None, e=None, sigma=None, mu=None):
    """exponential"""
    return (c * np.exp(d * x)) 

def f3_a(x, a=None, b=None, c=None, d=None, e=None, sigma=None, mu=None):
    """exponential"""
    return a + (c * np.exp(d * x)) 

def f123(x, a=None, b=None, c=None, d=None, e=None, sigma=None, mu=None):
    """total fit function"""
    return f1(x, a, b, c, d, e, sigma, mu ) + f2(x, a, b, c, d, e, sigma, mu) + f3(x, a, b, c, d, e, sigma, mu)

def f12(x, a=None, b=None,c = None, d= None, e=None, sigma=None ,mu=None):
    return (a + b*x) + (e / sigma / sqrt_2pi) * np.exp(-((x - mu) / sigma) ** 2 / 2)


def f23(x, a = None, b = None, c=None, d=None, e=None, sigma=None, mu=None):
    return a + (c * np.exp(d * x))  + (e / sigma / sqrt_2pi) * np.exp(-((x - mu) / sigma) ** 2 / 2)

# =============================================================================
#     Exploration Functions
# =============================================================================

def f123_fit(stest, x,y,enable_bounds, initial_guess, fix_peak, vcmin_pp, vcmax):
    
    bounds = ((-np.inf, -np.inf, -np.inf, -np.inf, -np.inf,   0, -0.2),( np.inf,  np.inf,    1e-5,  np.inf,  np.inf, 0.5, 0.6))
    if enable_bounds:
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
        popt_obj, pcov = curve_fit(f123, x, y, maxfev=50000, p0=p0, bounds =bounds)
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
        'objective': 'f123',
        'a': a,
        'b': b,
        'c': c,
        'd': d,
        'e': e,
        'sigma': sigma,
        'mu': mu
        }
    return params, pcov
    
    
def f12_fit(stest, x,y,enable_bounds, initial_guess, fix_peak, vcmin_pp, vcmax):
    bounds = (-np.inf,np.inf)
    if enable_bounds:
        bounds = ((-np.inf, 0, -np.inf, 0, 0),( np.inf,  np.inf, np.inf,  np.inf, 1))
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
        'objective': 'f12',
        'a': a,
        'b': b,
        'c': c,
        'd': d,
        'e': e,
        'sigma': sigma,
        'mu': mu
        }
    return params, pcov


def f23_fit(stest, x,y,enable_bounds, initial_guess, fix_peak, vcmin_pp, vcmax):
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
        'objective': 'f23',
        'a': a,
        'b': b,
        'c': c,
        'd': d,
        'e': e,
        'sigma': sigma,
        'mu': mu
        }
    return params, pcov

def exploration_fit(df, obj, create_figures = True, fix_peak = False, initial_guess = False, limit_range = False, enable_bounds = False, show_f1 = True, show_f2 = True, show_f3 = True, show_residuals = False, focus_plot = True, save_dir = None):
    """
    Exploratory function to check the contribution of each sub function to the total fit function f123

    Parameters
    ----------
    show_f1 : Bool, optional
        Show f1 in plot. The default is True.
    show_f2 : Bool, optional
        Show f2 in plot. The default is True.
    show_f3 : Bool, optional
        Show f3 in plot. The default is True.
    focus_plot : Bool, optional
        Focus plot on the peak. The default is True.
    save_dir : string, optional
        Directory where the plots are stored. The default is None.

    Returns
    -------
    None.

    """
        
    for idx, stest in df.iterrows():
        sys.stdout.write('\rExecute exploration_fit_algorithm ' +obj +' {}/{}'.format(idx+1,df.shape[0]))
      
        directory  =  stest.directory
        label = stest.label
        feat_string = '_limR'*limit_range + '_iniG'*initial_guess + '_fixP'*fix_peak + '_enaB'*enable_bounds + '_sRes'*show_residuals + '_focused'*focus_plot
        if stest.v_current_max == -1:
            print('No Peak found for {}'.format(label))
        objective = {
            'f123': f123_fit,
            'f12': f12_fit,
            'f23': f23_fit}
    
        current = stest.measurement_up_current
        potential = stest.measurement_up_potential
    
        #Limit range of interest by using find_peak function
        vcmax = stest.v_current_max
        vcmin_pp = stest.v_current_min_pp
        icmax = stest.i_current_max
        
        if limit_range:
            pot_range_min = vcmax - 2*(vcmin_pp-vcmax)
            pot_range_max = vcmax + 2*(vcmin_pp-vcmax)
            
            x = potential[(potential>pot_range_min) & (potential < pot_range_max)]
            y = current[(potential>pot_range_min) & (potential < pot_range_max)]
        
        else:
            # pot_range_min = -0.2
            # pot_range_max = 0.6
            
            # x = potential[(potential>pot_range_min) & (potential < pot_range_max)]
            # y = current[(potential>pot_range_min) & (potential < pot_range_max)]
            fit_start = np.argmin(abs(potential + 0.2))
            fit_end = np.argmin(abs(potential - 0.8))

            x = potential[fit_start:fit_end]
            y = current[fit_start:fit_end]
        try:
            params, _ = objective[obj](stest, x,y,enable_bounds, initial_guess, fix_peak, vcmin_pp, vcmax)
            
            obj, a,b,c,d,e,sigma,mu = params.values()
            
            if create_figures:
                
                fig, axs = plt.subplots(2)
                fig.suptitle(label + obj + feat_string)
                
                # calculate the fit line
                y_total_fit = f123(x, a,b,c,d,e,sigma,mu)
                y_linear = f1(x, a,b,c,d,e,sigma,mu)
                y_gauss = f2(x, a,b,c,d,e,sigma,mu)
                y_exp = f3(x, a,b,c,d,e,sigma,mu)
    
                axs[0].plot(x, y,'-', label = 'data')
                axs[0].plot(x, y_total_fit, '--', color='red', label = 'f123')
                if show_f1:
                    axs[0].plot(x, y_linear, '--', label = 'f1')
                if show_f2:
                    axs[0].plot(x, y_gauss, '--', label = 'f2')
                if show_f3:
                    axs[0].plot(x, y_exp, '--', label = 'f3')
                    
                axs[0].grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
                axs[0].set_xlabel('potential [V]')
                axs[0].set_ylabel('current [A]')
                axs[0].legend()
                
                if True:
                    try:
                        max_voltage = stest.v_current_max
                        max_current = stest.i_current_max
                        axs[0].set_ylim(min(min(y),0), max_current*1.1)
                        # axs[1].set_ylim(min(y), max(y))
                    except:
                        print('Run find_max_V2 first!!')
            
                if show_residuals:
                    res = (y_total_fit-y)
                    axs[1].plot(x, res, label = 'residuals f123 - data')
                    axs[1].set_xlabel('potential [V]')
                    axs[1].axhline(0, linestyle = '--',c='gray', linewidth = 0.2)
                    axs[1].set_ylabel('residuals in [A]')
                    # axs[1].set_ylim([max(abs(res)), -max(abs(res))])
                else:
                    #Plot Overview
                    v_ov_start = -0.2
                    v_ov_end = 0.8
                    x = potential[(potential>v_ov_start) & ( potential < v_ov_end)]
                    y = current[(potential>v_ov_start) & ( potential < v_ov_end)]
                    # calculate the fit line
                    y_total_fit = f123(x, a,b,c,d,e,sigma,mu)
                    y_linear = f1(x, a,b,c,d,e,sigma,mu)
                    y_gauss = f2(x, a,b,c,d,e,sigma,mu)
                    y_exp = f3(x, a,b,c,d,e,sigma,mu)
        
                    axs[1].plot(x, y, '-', label = 'data')
                    axs[1].plot(x, y_total_fit, '--', color='red', label = obj)
                    if show_f1:
                        axs[1].plot(x, y_linear, '--', label = 'f1')
                    if show_f2:
                        axs[1].plot(x, y_gauss, '--', label = 'f2')
                    if show_f3:
                        axs[1].plot(x, y_exp, '--', label = 'f3')
                        
                    axs[1].grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
                    axs[1].set_xlabel('potential [V]')
                    axs[1].set_ylabel('current [A]')
                    axs[1].legend()
                    
                
                
                        
                if save_dir is None:
                    save_dir = directory
                    label = ''
                
                save_dir_final = save_dir + obj + '/' + obj + feat_string +'/'
                Path(save_dir_final).mkdir(parents=True, exist_ok=True)
                fig.savefig(save_dir_final + label + obj + feat_string + '.png', dpi=600, format='png')
                #plt.show()
                plt.close()
            
        except:
            sys.stdout.write('\n {} Failed \n'.format(label))
            params = None
            
        #Store params in df
        df.loc[idx, obj + feat_string + '_params'] = [params]
    sys.stdout.write('\n')
    
    

def evaluate_r_squared(df, range_sigma = 3):
    """
    go through all parameter fit functions in df and evaluate the squared error. Store r in df.

    Parameters
    ----------
    df : TYPE
        DESCRIPTION.

    Returns
    -------
    None.

    """
    for idx, stest in df.iterrows():
        sys.stdout.write('\rExecute evaluate_r_squared {}/{}'.format(idx+1, df.shape[0]))
        objectives = {
            'f123': f123,
            'f12': f12,
            'f23': f23
            }
        for fit_props in filter(lambda col: 'params' in col, df.columns):
            try:
                fit_params = stest[fit_props]
                objective_label = fit_params['objective']
                params_values = list(fit_params.values())[1:]
                
                
                x_min = fit_params['mu'] - range_sigma*fit_params['sigma']
                x_max = fit_params['mu'] + range_sigma*fit_params['sigma']
                
                #Get the potential of the data points in that region
                current = stest.measurement_up_current
                potential = stest.measurement_up_potential
                x_potential = potential[(potential>x_min) & (potential < x_max)]
                y_data = current[(potential>x_min) & (potential < x_max)]
                
                y_fit = objectives[objective_label](x_potential,*params_values)
                r_squared = sum((y_data-y_fit)**2)
                
                #Store params in df
                df.loc[idx,fit_props.replace('params','r_squared')] = r_squared
            
            except:
                print('Error in evaluate_r_squared for {} : {}'.format(stest.label,fit_props ))
                df.loc[idx,fit_props.replace('params','r_squared')] = None
                


def plot_comparsion(df, feat_string, show_f2, show_residuals = False, save_dir = None):
    """
    Go through the measurements and plot each function in the same plot. 

    Parameters
    ----------
    df : TYPE
        DESCRIPTION.
    save_dir : TYPE, optional
        DESCRIPTION. The default is None.

    Returns
    -------
    None.

    """
    for idx, stest in df.iterrows():
        sys.stdout.write('\rExecute plot_comparsion {}/{}'.format(idx+1, df.shape[0])) 
        directory  =  stest.directory
        label = stest.label
        
        current = stest.measurement_up_current
        potential = stest.measurement_up_potential
        
        objectives = {
            'f123': f123,
            'f12': f12,
            'f23': f23
            }
        

        
        #get the peak
        vcmax = stest.v_current_max
        vcmin_pp = stest.v_current_min_pp
        icmax = stest.i_current_max
        
        if 'limR' in feat_string and False:
            pot_range_min = vcmax - 2*(vcmin_pp-vcmax)
            pot_range_max = vcmax + 2*(vcmin_pp-vcmax)
            
            x_potential = potential[(potential>pot_range_min) & (potential < pot_range_max)]
            y_current = current[(potential>pot_range_min) & (potential < pot_range_max)]
        else:
            pot_range_min = -0.2
            pot_range_max = 0.8
            
            x_potential = potential[(potential>pot_range_min) & (potential < pot_range_max)]
            y_current = current[(potential>pot_range_min) & (potential < pot_range_max)]
                    
        fig, axs = plt.subplots(2)
        fig.suptitle(label + feat_string)
        
        
        axs[0].plot(x_potential, y_current,'-', label = 'data')
        if not show_residuals:
            axs[1].plot(x_potential, y_current,'-', label = 'data')
        
        for fit_props in filter(lambda col: 'params' in col, df.columns):
            try:
                fit_params = stest[fit_props]
                objective_label = fit_params['objective']
                params_values = list(fit_params.values())[1:]
                r_squared = format(stest[fit_props.replace('params','r_squared')], '.1e')
            
                color = next(axs[0]._get_lines.prop_cycler)['color']
                y_fit = objectives[objective_label](x_potential,*params_values)
                axs[0].plot(x_potential, y_fit,'--', label = objective_label, color = color)
                
                if show_f2:
                    y_fit_f2 = f2(x_potential,*params_values)
                    axs[0].plot(x_potential, y_fit_f2,'--', color = color, linewidth = 0.2)
                    
                if show_residuals:
                    res = (y_current-y_fit)
                    axs[1].plot(x_potential, res, label = 'r2 = ' + str(r_squared), color = color)
                    # axs[1].fill(0, res, color = color, alpha =0.2)
                else:
                    axs[1].plot(x_potential, y_fit,'--', label = 'r2 = ' + str(r_squared), color = color)
                

            except:
                print('Error in plot_comparsion for {} : {}'.format(stest.label,fit_props ))

        axs[0].grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
        axs[0].set_xlabel('potential [V]')
        axs[0].set_ylabel('current [A]')
        axs[0].legend()
        axs[0].set_ylim(min(min(y_current),0), max(y_current)*1.1)
        
        if show_residuals:
            axs[1].set_xlabel('potential [V]')
            axs[1].set_ylabel('residuals in [A]')
            axs[1].axhline(0, linestyle = '--',c='gray', linewidth = 0.2)
            axs[1].set_xlim(vcmax -2*(vcmin_pp-vcmax), vcmin_pp + 0.1)
            axs[1].legend()
        else:
            
            axs[1].grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
            axs[1].set_xlabel('potential [V]')
            axs[1].set_ylabel('current [A]')
            axs[1].legend()
            pot_range_min = vcmax - 2*(vcmin_pp-vcmax)
            pot_range_max = vcmax + 2*(vcmin_pp-vcmax)
            axs[1].set_ylim(min(min(y_current),0), icmax*1.1)
            axs[1].set_xlim(pot_range_min, pot_range_max)
                
        
                
        if save_dir is None:
            save_dir = directory
            label = ''
        save_dir_final = save_dir + 'Comparison Plots/comp' + feat_string + '/'
        Path(save_dir_final).mkdir(parents=True, exist_ok=True)
        fig.savefig(save_dir_final + label + feat_string + '.png', dpi=600, format='png')
        #plt.show()
        plt.close()
                                               
    

def exploration_find_peak(df, cutoff = 0.8, save_dir = None):
    """
    Same as find_max_v2 function but with implemented plotting for exploration
    """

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
            
        save_dir_final = save_dir + 'Find Max 2.1/' 
        Path(save_dir_final).mkdir(parents=True, exist_ok=True)
        fig.savefig(save_dir_final + stest.label + 'find_max' + '.png', dpi=600, format='png')
        #plt.show()
        plt.close()

    return df.i_current_max.values

def exploration_fit_f12(df, limit_range=False, enable_bounds= False, fix_peak = False, show_residuals = False, focus_plot = False, save_dir = None):
        
    for idx, stest in df.iterrows():
        sys.stdout.write('\rExecute exploration_f12 {}/{}'.format(idx+1, df.shape[0]))
        directory  =  stest.directory
        label = stest.label
        
        current = stest.measurement_up_current
        potential = stest.measurement_up_potential
    
        #Limit range of interest by using find_peak function
        vcmax = stest.v_current_max
        vcmin_pp = stest.v_current_min_pp
        icmax = stest.i_current_max

        if limit_range:
            pot_range_min = vcmax -2*(vcmin_pp-vcmax)
            pot_range_max = vcmin_pp + 0.1
            
            x = potential[(potential>pot_range_min) & (potential < pot_range_max)]
            y = current[(potential>pot_range_min) & (potential < pot_range_max)]
            
        else:
            fit_start = np.argmin(abs(potential + 0.2))
            fit_end = np.argmin(abs(potential - 0.8))
    
            x = potential[fit_start:fit_end]
            y = current[fit_start:fit_end]

        bounds = (-np.inf,np.inf)
        if enable_bounds:

            bounds = ((-np.inf, 0, 0, 0, 0),( np.inf,  np.inf, np.inf,  np.inf, 0.4))
        

        try:
            if not fix_peak:
                popt_obj, pcov = curve_fit(f12, x, y, maxfev=50000, p0 = ( 1e-6,  1e-6, 1e-6,  (vcmin_pp-vcmax)/3, vcmax), bounds=bounds)
                a,b,e,sigma,mu = popt_obj
            else:
                fixed_mu = stest.v_current_max
                icmax = stest.i_current_max
                popt_obj, pcov = curve_fit(lambda x, a, b, sigma: f12(x, a=a, b=b, e = (icmax-(a+b*fixed_mu))*sqrt_2pi*sigma, sigma=sigma, mu = fixed_mu), x, y, maxfev=50000, p0 = ( 1e-6,  1e-6,  vcmin_pp-vcmax), bounds = bounds)
                a,b,sigma = popt_obj
                e = (icmax-(a+b*fixed_mu))*sqrt_2pi*sigma
                mu = fixed_mu
                c,d = 0
                
            params = {
                'objective': 'f12',
                'a': a,
                'b': b,
                'c': c,
                'd': d,
                'e': e,
                'sigma': sigma,
                'mu': mu
                }
            
            # calculate the fit line
            y_total_fit = f12(x, a,b,e,sigma,mu)
            y_linear = f1(x, a = a, b = b)
            y_gauss = f2(x, e = e, sigma = sigma, mu = mu)
            
            fig, axs = plt.subplots(2)
            fig.suptitle(label + '_JB02_f12')

            axs[0].plot(x, y, '-', label = 'data')
            axs[0].plot(x, y_total_fit, '--', color='darkred', label = 'f12')
            if True:
                axs[0].plot(x, y_linear, '--', label = 'f1')
            if True:
                axs[0].plot(x, y_gauss, '--', label = 'f2')
            # if False:
            #     axs[0].plot(x, y_exp, '--', color='blue', label = 'f3')
                
            axs[0].grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
            axs[0].set_xlabel('potential [V]')
            axs[0].set_ylabel('current [A]')
            axs[0].legend()
            #axs[0].set_xlim((-0.2, 0.8))
            
            if show_residuals:
                #Plot residuals            
                res = (y_total_fit-y)
                axs[1].plot(x, res, label = 'residuals f123 - data')
                axs[1].set_xlabel('potential [V]')
                axs[1].axhline(0, linestyle = '--',c='gray', linewidth = 0.2)
                axs[1].set_ylabel('residuals in [A]')
                # axs[1].set_ylim([max(abs(res)), -max(abs(res))])
            else:
                #Plot Overview
                v_ov_start = -0.2
                v_ov_end = 0.8
                x_ov = potential[(potential>v_ov_start) & ( potential < v_ov_end)]
                y_ov = current[(potential>v_ov_start) & ( potential < v_ov_end)]
                # calculate the fit line
                y_ov_total_fit = f12(x_ov, a,b,e,sigma,mu)
                y_ov_linear = f1(x_ov, a = a, b = b)
                y_ov_gauss = f2(x_ov, e = e, sigma = sigma, mu = mu)
                axs[1].plot(x_ov, y_ov, '-', label = 'data')
                axs[1].plot(x_ov, y_ov_total_fit, '--', color='darkred', label = 'f12')
                if True:
                    axs[1].plot(x_ov, y_ov_linear, '--', label = 'f1')
                if True:
                    axs[1].plot(x_ov, y_ov_gauss, '--', label = 'f2')
                # if False:
                #     axs[0].plot(x, y_exp, '--', color='blue', label = 'f3')
                    
                axs[1].grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
                axs[1].set_xlabel('potential [V]')
                axs[1].set_ylabel('current [A]')
                axs[1].legend()
                #axs[0].set_xlim((-0.2, 0.8))
            
            
            if focus_plot:
                try:
                    max_voltage = stest.v_current_max
                    max_current = stest.i_current_max
                    axs[0].set_ylim(min(y), max_current*1.1)
                    # axs[1].set_ylim(min(y), max(y))
                except:
                    print('Run find_max_V2 first!!')
                    
            if save_dir is None:
                save_dir = directory
                label = ''
            
            fig.savefig(save_dir + label + '_f12' +'_enaB'*enable_bounds + '_fixP'*fix_peak + '_limR'*limit_range + '.png', dpi=600, format='png')
            #plt.show()
            plt.close()
            
        except Exception as e:
            sys.stdout.write('\n {} Failed \n'.format(label))
            print(e)
            pass
    sys.stdout.write('\n')
    
def exploration_fit_f23(df, limit_range=False, enable_bounds= False, fix_peak = False, show_residuals = False, focus_plot = False, save_dir = None):
        
    for idx, stest in df.iterrows():
        sys.stdout.write('\rExecute exploration_jb02_f23 {}/{}'.format(idx+1,df.shape[0]))
        directory  =  stest.directory
        label = stest.label
        
        current = stest.measurement_up_current
        potential = stest.measurement_up_potential
    
        #Limit range of interest by using find_peak function
        vcmax = stest.v_current_max
        vcmin_pp = stest.v_current_min_pp
        icmax = stest.i_current_max

        if limit_range:
            pot_range_min = vcmax -2*(vcmin_pp-vcmax)
            pot_range_max = vcmin_pp + 0.1
            
            x = potential[(potential>pot_range_min) & (potential < pot_range_max)]
            y = current[(potential>pot_range_min) & (potential < pot_range_max)]
            
        else:
            fit_start = np.argmin(abs(potential + 0.2))
            fit_end = np.argmin(abs(potential - 0.8))
    
            x = potential[fit_start:fit_end]
            y = current[fit_start:fit_end]

        bounds = (-np.inf,np.inf)
        if enable_bounds:

            bounds = ((-np.inf, -np.inf, 0, 0, -np.inf,  -np.inf),( np.inf,  np.inf,   np.inf,  np.inf,  np.inf,  np.inf))
        

        try:
            if not fix_peak:
                popt_obj, pcov = curve_fit(f23, x, y, maxfev=50000, p0 = ( 0, 1e-6,  1e-6, 1e-6,  vcmin_pp-vcmax, vcmax),bounds = bounds)
                a, c,d,e,sigma,mu = popt_obj
            
            else:
                fixed_mu = stest.v_current_max
                icmax = stest.i_current_max
                popt_obj, pcov = curve_fit(lambda x, a, c, d, sigma: f23(x, a=a, c=c,d=d, e = (icmax-f3_a(fixed_mu,a=a,c=c,d=d))*sqrt_2pi*sigma, sigma=sigma, mu = fixed_mu), x, y, maxfev=50000, p0 = (0, 1e-6,  1e-6,  vcmin_pp-vcmax))
                a,c,d,sigma = popt_obj
                e = (icmax-f3_a(fixed_mu,a=a,c=c,d=d))*sqrt_2pi*sigma
                mu = fixed_mu
            
            
            # calculate the fit line
            y_total_fit = f23(x, *popt_obj)
            y_gauss = f2(x, e = e, sigma = sigma, mu = mu)
            y_exp = f3_a(x, a = a, c = c, d = d)
            
            fig, axs = plt.subplots(2)
            fig.suptitle(label + '_f23')

            axs[0].plot(x, y, '-', label = 'data')
            axs[0].plot(x, y_total_fit, '--', color='darkred', label = 'f23')
            if True:
                axs[0].plot(x, y_exp, '--', label = 'f3_a')
            if True:
                axs[0].plot(x, y_gauss, '--', label = 'f2')
            # if False:
            #     axs[0].plot(x, y_exp, '--', color='blue', label = 'f3')
                
            axs[0].grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
            axs[0].set_xlabel('potential [V]')
            axs[0].set_ylabel('current [A]')
            axs[0].legend()
            #axs[0].set_xlim((-0.2, 0.8))
            
            if show_residuals:
                #Plot residuals            
                res = (y_total_fit-y)
                axs[1].plot(x, res, label = 'residuals f123 - data')
                axs[1].set_xlabel('potential [V]')
                axs[1].axhline(0, linestyle = '--',c='gray', linewidth = 0.2)
                axs[1].set_ylabel('residuals in [A]')
                # axs[1].set_ylim([max(abs(res)), -max(abs(res))])
            else:
                #Plot Overview
                v_ov_start = -0.2
                v_ov_end = 0.8
                x_ov = potential[(potential>v_ov_start) & ( potential < v_ov_end)]
                y_ov = current[(potential>v_ov_start) & ( potential < v_ov_end)]
                # calculate the fit line
                y_ov_total_fit = f23(x_ov, *popt_obj)
                y_ov_exp = f3_a(x_ov, a = a, c = c, d = d)
                y_ov_gauss = f2(x_ov, e = e, sigma = sigma, mu = mu)
                axs[1].plot(x_ov, y_ov, '-', label = 'data')
                axs[1].plot(x_ov, y_ov_total_fit, '--', color='darkred', label = 'f23')
                if True:
                    axs[1].plot(x_ov, y_ov_exp, '--', label = 'f3_a')
                if True:
                    axs[1].plot(x_ov, y_ov_gauss, '--', label = 'f2')
                # if False:
                #     axs[0].plot(x, y_exp, '--', color='blue', label = 'f3')
                    
                axs[1].grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
                axs[1].set_xlabel('potential [V]')
                axs[1].set_ylabel('current [A]')
                axs[1].legend()
                #axs[0].set_xlim((-0.2, 0.8))
            
            
            if focus_plot:
                try:
                    max_voltage = stest.v_current_max
                    max_current = stest.i_current_max
                    axs[0].set_ylim(min(y), max_current*1.1)
                    # axs[1].set_ylim(min(y), max(y))
                except:
                    print('Run find_max_V2 first!!')
                    

            if save_dir is None:
                save_dir = directory
                label = ''
            
            fig.savefig(save_dir + label + '_f23' +'_enaB'*enable_bounds + '_fixP'*fix_peak + '_limR'*limit_range + '.png', dpi=600, format='png')
            #plt.show()
            plt.close()
            
        except Exception as e:
            sys.stdout.write('\n {} Failed \n'.format(label))
            print(e)
            pass
    sys.stdout.write('\n')


def evaluate(df):
    data = {}
    for fit_props in filter(lambda col: 'params' in col, df.columns):
        label = fit_props.replace('_params','')
        f2_e = [df[fit_props][i]['e'] for i in range(len(df))]
        r_sq = [df[label + '_r_squared'][i]for i in range(len(df))]
        data[label]= {
            'Au_Concentration [OD]': [int(l[-2:])/10 for l in df.label.values],
            'e': f2_e,
            'r': np.sqrt(r_sq) }
        
# =============================================================================
#   Main Function
# =============================================================================
if __name__ == '__main__':
    od_concentrations = ['03']
    for od_concentration in od_concentrations:
        od_concentration = str(od_concentration)
        concentration_folder = folder_prefix + od_concentration + '/'
        sys.stdout.write('Processing {} \n'.format(concentration_folder))
        am = Autolab_Measurement()
        
        #Go through the test folders and add measurement data
        
        _dir= path_to_measurements + concentration_folder
        sys.stdout.write('Add Data to DataFrame..')
        for test_folder in sorted(os.listdir(_dir)):
            if os.path.isdir(_dir + test_folder) and ('Test' in test_folder or 'Strip' in test_folder):
                
                test_label = test_folder + '_OD_' + od_concentration
        
                am.add_data_prescan(_dir + test_folder + '/', next(filter(lambda txt: '(1).txt' in txt, sorted(os.listdir(_dir + test_folder)))), test_label)
                am.add_data_measurement(_dir + test_folder + '/', next(filter(lambda txt: '(3).txt' in txt, sorted(os.listdir(_dir + test_folder)))), test_label)
        sys.stdout.write('\n')
        
        #create new dict for concentration if needed:
        save_dir = save_folder_dir + folder_prefix + od_concentration
        Path(save_dir).mkdir(parents=True, exist_ok=True)
        save_dir = save_dir + '/'  
        
        ###Exploration
        
        #Features
        limit_range = True
        initial_guess = True #Always on, not connected
        fix_peak = False
        enable_bounds = False
        show_residuals = False
        focus_plot = False #Not used
        
        feat_string = '_limR'*limit_range + '_iniG'*initial_guess + '_fixP'*fix_peak + '_enaB'*enable_bounds + '_sRes'*show_residuals + '_focused'*focus_plot
        
        ###Processing###
        am.smoothen_data('measurement_up_current')
        am.proc_find_peak()


        ### For comparison of the funcitons with same settings
             
        exploration_fit(am.dataFrame, 'f123', create_figures=(False), limit_range = limit_range, initial_guess=(initial_guess), fix_peak = fix_peak, enable_bounds=(enable_bounds), focus_plot=(focus_plot), show_residuals = show_residuals, save_dir = save_dir + '/')
        exploration_fit(am.dataFrame, 'f12', create_figures=(False), limit_range = limit_range, initial_guess=(initial_guess), fix_peak = fix_peak, enable_bounds=(enable_bounds), focus_plot=(focus_plot), show_residuals = show_residuals, save_dir = save_dir + '/')
        exploration_fit(am.dataFrame, 'f23', create_figures=(False), limit_range = limit_range, initial_guess=(initial_guess), fix_peak = fix_peak, enable_bounds=(enable_bounds), focus_plot=(focus_plot), show_residuals = show_residuals, save_dir = save_dir + '/')
        evaluate_r_squared(am.dataFrame)
        
        plot_comparsion(am.dataFrame, feat_string, show_f2=True,show_residuals = show_residuals, save_dir=save_dir)

        #Save Dataframe
        save_dir = save_folder_dir + folder_prefix + od_concentration + '/' + 'Data Tables/'
        Path(save_dir).mkdir(parents=True, exist_ok=True)
        am.dataFrame.to_csv(save_dir + od_concentration + '_'+ feat_string + '.csv')
        


# =============================================================================
#         Inspect each function indivudal!
# =============================================================================

        # #Apply Exploration FitF123 (no Features)
        # save_dir = save_folder_dir + folder_prefix + od_concentration + '/' + 'f123/' + 'f123' + feat_string
        # Path(save_dir).mkdir(parents=True, exist_ok=True)
        # exploration_fit(am.dataFrame, 'f123', limit_range = limit_range, fix_peak = fix_peak, enable_bounds=(enable_bounds), focus_plot=(focus_plot), show_residuals = show_residuals, save_dir = save_dir + '/')
        
        
        # #Apply Exploration FitF12 (no Features)
        # save_dir = save_folder_dir + folder_prefix + od_concentration + '/' + 'f12/' + 'f12' + feat_string
        # Path(save_dir).mkdir(parents=True, exist_ok=True)
        # exploration_fit(am.dataFrame, 'f12', limit_range = limit_range, fix_peak = fix_peak, enable_bounds=(enable_bounds), focus_plot=(focus_plot), show_residuals = show_residuals, save_dir = save_dir + '/')
        
        

        # #Apply Exploration FitF23 (no Features)
        # save_dir = save_folder_dir + folder_prefix + od_concentration + '/' + 'f23/' + 'f23' + feat_string
        # Path(save_dir).mkdir(parents=True, exist_ok=True)
        # exploration_fit(am.dataFrame, 'f23', limit_range = limit_range, fix_peak = fix_peak, enable_bounds=(enable_bounds), focus_plot=(focus_plot), show_residuals = show_residuals, save_dir = save_dir + '/')
        
        # evaluate_r_squared(am.dataFrame)
        
        # #Save Dataframe
        # save_dir = save_folder_dir + folder_prefix + od_concentration + '/' + 'Data Tables/'
        # Path(save_dir).mkdir(parents=True, exist_ok=True)
        # am.dataFrame.to_csv(save_dir + od_concentration + '_'+ feat_string + '.csv')
        
        