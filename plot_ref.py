#from math import comb, factorial
import numpy as np
from scipy.special import comb

import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm, TwoSlopeNorm

import pandas as pd


N = 100

#def number_schemat(tetta, d, N):
#    return (N-tetta) * 2**d * comb(tetta-1, d-2)


def np_number_schemat(vector, N):
    # vector[...,0] is d
    # vector[...,1] is tetta
    return (N-vector[...,1]) * 2**vector[...,0] * comb(vector[...,1]-1, vector[...,0]-2)
    #return (N-vector[...,1]) * comb(vector[...,1]-1, vector[...,0]-2)
    
l_d = np.arange(2, N+1, dtype='double') # [2, N]
l_tetta = np.arange(1, N, dtype='double') # [1, N-1]

# Create meshgrid for all combinations
D, T = np.meshgrid(l_d, l_tetta, indexing='ij')

# Stack to get shape [2, len(l_tetta), len(l_d)]
result = np.stack([D, T], axis=-1)

number_schemat = np_number_schemat(result, N)

# 1. Plot the number of schata
plt.imshow(number_schemat.T, 
           cmap='nipy_spectral', 
           norm=LogNorm(), 
           aspect='auto',
           #extent = [2, N, 1, N-1],
           origin='lower'
           )
plt.colorbar()
#plt.gca().invert_yaxis()

plt.xlabel(f'$\delta$', size=17)
plt.ylabel(f'$\\theta$', size=17)

#plt.title(f'Number of schemata H($\delta$, $\\theta$)', size=15)
plt.savefig(f'fig_1_N{N}.png', bbox_inches='tight', dpi=1000)
#plt.title(f'Количество схемат H($\delta$, $\\theta$)', size=15)
plt.savefig(f'fig_1_N{N}.png', bbox_inches='tight', dpi=1000)

plt.show()

# 2. Plot number of effective growing scemata with GA lines
p_mut_ind = 0.05*N #0.01*N , 0.05*N
p_cross = 1

# Расчитаем соотношение количества эффективных схемат ГГА к ГА
number_schemat_GA = np.ma.masked_where(p_cross * result[...,1] / (N-1) + p_mut_ind / N * result[...,0] > 1 , number_schemat)

rat_EGS = number_schemat_GA.sum() / number_schemat.sum()

# Создаем линии
x1 = np.array([N/p_mut_ind*(1-p_cross), N])
y1 = np.array([N-1, (N-1)/p_cross*(1-p_mut_ind)])

# Отображаем изображение
plt.imshow(number_schemat.T, 
           cmap='nipy_spectral', 
           norm=LogNorm(), 
           aspect='auto',
           extent = [2, N, 1, N-1],
           origin='lower')

# Добавляем линии
#plt.plot(x1, y1, 'r-', linewidth=2, label='GA')
plt.plot(x1, y1, 'r-', linewidth=2, label='ГА')

# Добавляем штриховку под линиями
x_fill1 = np.linspace(*x1, 100)
y_fill1 = np.interp(x_fill1, x1, y1)
plt.fill_between(x_fill1, 0, y_fill1, color='red', alpha=0.15, hatch='///')

# Добавляем надпись в правый нижний угол
plt.text(N-3, 4, 
         #f'GS GA/Total ratio = {rat_EGS:.2e}', # N-0.5, 1.5 | N-3, 4
         f'Отношение РС ГА/Всего схемат = {rat_EGS:.2e}', # N-0.5, 1.5 | N-3, 4
         horizontalalignment='right', verticalalignment='bottom', 
         fontsize=12, bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.9))


# Set fixed min and max values for x and y axes
plt.xlim(2, N)  # Min x = 2, Max x = N
plt.ylim(1, N-1)  # Min y = 1, Max y = N-1

plt.colorbar()
plt.xlabel(f'$\delta$', size=17)
plt.ylabel(f'$\\theta$', size=17)
#plt.title(f'Number of schemata H($\delta$, $\\theta$)', size=15)
plt.title(f'Количество схемат H($\delta$, $\\theta$)', size=15)
plt.legend(loc='center right', fontsize=12)

plt.savefig(f'fig_2_N{N}_ru.png', bbox_inches='tight', dpi=1000)
plt.show()

# 3. Count number of effective growing scemata with GA and GGA
p_mut_ind = 0.05*N #0.01*N , 0.05*N
p_cross = 1

result.shape, number_schemat.shape

number_schemat_GA = np.ma.masked_where(p_cross * result[...,1] / (N-1) + p_mut_ind / N * result[...,0] > 1 , number_schemat)
number_schemat_GGA = np.ma.masked_where(p_cross * result[...,1] / (N-1) + p_mut_ind / 2 / N * result[...,0] > 1 , number_schemat)

print(f'GA / Total = {number_schemat_GA.sum() / number_schemat.sum()}')
print(f'GGA / Total = {number_schemat_GGA.sum() / number_schemat.sum()}') 
print(f'GGA / GA = {number_schemat_GGA.sum() / number_schemat_GA.sum()}')

# 4. Plot lines of number of effective growing scemata with GA and GGA. Count them
p_mut_ind = 0.05*N #0.01*N , 0.05*N
p_cross = 1

# Расчитаем соотношение количества эффективных схемат ГГА к ГА
number_schemat_GA = np.ma.masked_where(p_cross * result[...,1] / (N-1) + p_mut_ind / N * result[...,0] > 1 , number_schemat)
number_schemat_GGA = np.ma.masked_where(p_cross * result[...,1] / (N-1) + p_mut_ind / 2 / N * result[...,0] > 1 , number_schemat)

rat_EGS = number_schemat_GGA.sum() / number_schemat_GA.sum()

# Создаем линии
x1 = np.array([N/p_mut_ind*(1-p_cross), N])
y1 = np.array([N-1, (N-1)/p_cross*(1-p_mut_ind)])

x2 = np.array([2*N/p_mut_ind*(1-p_cross), N])
y2 = np.array([N-1, (N-1)/p_cross*(1-p_mut_ind/2)])

# Отображаем изображение
plt.imshow(number_schemat.T, 
           cmap='nipy_spectral', 
           norm=LogNorm(), 
           aspect='auto',
           extent = [2, N, 1, N-1],
           origin='lower')

# Добавляем линии
#plt.plot(x1, y1, 'r-', linewidth=2, label='GA')
#plt.plot(x2, y2, 'm--', linewidth=2, label='GGA')
plt.plot(x1, y1, 'r-', linewidth=2, label='ГА')
plt.plot(x2, y2, 'm--', linewidth=2, label='ГГА')

# Добавляем штриховку под линиями
x_fill1 = np.linspace(*x1, 100)
y_fill1 = np.interp(x_fill1, x1, y1)
plt.fill_between(x_fill1, 0, y_fill1, color='red', alpha=0.2, hatch='///')

x_fill2 = np.linspace(*x2, 100)
y_fill2 = np.interp(x_fill2, x2, y2)
plt.fill_between(x_fill2, 0, y_fill2, color='m', alpha=0.2, hatch='\\\\')

# Set fixed min and max values for x and y axes
plt.xlim(2, N)  # Min x = 2, Max x = N
plt.ylim(1, N-1)  # Min y = 1, Max y = N-1

plt.colorbar()
plt.xlabel(f'$\delta$', size=17)
plt.ylabel(f'$\\theta$', size=17)
#plt.title(f'Number of schemata H($\delta$, $\\theta$)', size=15)
plt.title(f'Количество схемат H($\delta$, $\\theta$)', size=15)
plt.legend(loc='center right', fontsize=12)

# Добавляем надпись в правый нижний угол
plt.text(N-3, 4, 
         #f'GS GGA/GA ratio={rat_EGS:.2e}', # N-0.5, 1.5 | N-3, 4
         f'Отношение РС ГГА/ГА={rat_EGS:.2e}', # N-0.5, 1.5 | N-3, 4
         horizontalalignment='right', verticalalignment='bottom', 
         fontsize=12, bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.9))

plt.savefig(f'fig_3_N{N}_ru.png', bbox_inches='tight', dpi=1000)
plt.show()

# 5. Plot number of effective growing scemata with GA and GGA varuing ${}^{\overline{f^F}}/_{\overline{f}}$
p_mut_ind = 0.05*N #0.01*N , 0.05*N
p_cross = 1
f_f_over_f_mean = 1.8

# Расчитаем соотношение количества эффективных схемат ГГА к ГА
number_schemat_GA = np.ma.masked_where(p_cross * result[...,1] / (N-1) + p_mut_ind / N * result[...,0] > 1 , number_schemat)
number_schemat_GGA = np.ma.masked_where(p_cross * result[...,1] / (N-1) + p_mut_ind * f_f_over_f_mean / 2 / N * result[...,0] > 1 , number_schemat)

rat_EGS = number_schemat_GGA.sum() / number_schemat_GA.sum()

# Создаем линии
x1 = np.array([N/p_mut_ind*(1-p_cross), N])
y1 = np.array([N-1, (N-1)/p_cross*(1-p_mut_ind)])

x2 = np.array([2*N/p_mut_ind/f_f_over_f_mean*(1-p_cross), N])
y2 = np.array([N-1, (N-1)/p_cross*(1-p_mut_ind*f_f_over_f_mean/2)])

# Отображаем изображение
plt.imshow(number_schemat.T, 
           cmap='nipy_spectral', 
           norm=LogNorm(), 
           aspect='auto',
           extent = [2, N, 1, N-1],
           origin='lower')

# Добавляем линии
#plt.plot(x1, y1, 'r-', linewidth=2, label='GA')
#plt.plot(x2, y2, 'm--', linewidth=2, label='GGA')
plt.plot(x1, y1, 'r-', linewidth=2, label='ГА')
plt.plot(x2, y2, 'm--', linewidth=2, label='ГГА')

# Добавляем штриховку под линиями
x_fill1 = np.linspace(*x1, 100)
y_fill1 = np.interp(x_fill1, x1, y1)
plt.fill_between(x_fill1, 0, y_fill1, color='red', alpha=0.2, hatch='///')

x_fill2 = np.linspace(*x2, 100)
y_fill2 = np.interp(x_fill2, x2, y2)
plt.fill_between(x_fill2, 0, y_fill2, color='m', alpha=0.2, hatch='\\\\')

# Set fixed min and max values for x and y axes
plt.xlim(2, N)  # Min x = 2, Max x = N
plt.ylim(1, N-1)  # Min y = 1, Max y = N-1

plt.colorbar()
plt.xlabel(f'$\delta$', size=17)
plt.ylabel(f'$\\theta$', size=17)
#plt.title(f'Number of schemata H($\delta$, $\\theta$)', size=15)
plt.title(f'Количество схемат H($\delta$, $\\theta$)', size=15)
plt.legend(loc='center right', fontsize=12)

# Добавляем надпись в правый нижний угол
plt.text(N-3, 4, 
         #f'GS GGA/GA ratio={rat_EGS:.2e}', # N-0.5, 1.5 | N-3, 4
         f'Отношение РС ГГА/ГА схемат={rat_EGS:.2e}', # N-0.5, 1.5 | N-3, 4
         horizontalalignment='right', verticalalignment='bottom', 
         fontsize=12, bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.9))

# Добавляем надпись в правый нижний угол
plt.text(N-3, 15, r'${}^{\overline{f^F}}/_{\overline{f}}=$' + str(f_f_over_f_mean), # N-0.5, 1.5 | N-3, 4
         horizontalalignment='right', verticalalignment='bottom', 
         fontsize=14, bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.9))

plt.savefig(f'fig_4_N{N}_fratio{f_f_over_f_mean}_ru.png', bbox_inches='tight', dpi=1000)
plt.show()

# 6.Plotting GGA multiplication component to crossover summand
def GGA_sel_mult(x):
    return x * (2-x)#x**2

def GGA_mut_mult(x):
    return x / 2

# Plot GGA_mut_mult(kappa) for kappa in [0, 4] as a publication-quality figure
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2, 1000)
y1 = GGA_sel_mult(x)
y2 = GGA_mut_mult(x)

plt.figure(figsize=(6, 4), dpi=300)
#plt.plot(x, y1, color='blue', linewidth=2, linestyle='-', label='Selection mult.')
#plt.plot(x, y2, color='red', linewidth=2, linestyle='-', label='Mutation mult.')
plt.plot(x, y1, color='blue', linewidth=2, linestyle='-', label='Селекционный множ.')
plt.plot(x, y2, color='red', linewidth=2, linestyle='-', label='Мутационный множ.')
plt.xlabel(r'${}^{\overline{f^F}}/_{\overline{f}}$', fontsize=16)
plt.ylabel('Selection multiplier', fontsize=16)
#plt.title("GGA's multipliers in scema theorem", fontsize=15)
plt.grid(True, which='both', linestyle='--', linewidth=0.5, alpha=0.7)
plt.legend(fontsize=12, bbox_to_anchor=(0.53, 0.8))

# Add vertical and horizontal lines to (1,1)
plt.axvline(x=1, ymin=0, ymax=2, color='black', linestyle=':', linewidth=1.3)
plt.axhline(y=1, xmin=0, xmax=2, color='black', linestyle=':', linewidth=1.3)
#plt.axhline(y=1, xmin=0.25, xmax=1, color='red', linestyle='-', linewidth=1.3)
#plt.scatter([1], [1], color='black', zorder=4, marker='o')

# Add horizontal arrows around vline x=1
arrow_y = 1.7
arrow_x_left_start = 0.98
arrow_x_left_end = 0.7
arrow_x_right_start = 1.02
arrow_x_right_end = 1.3
plt.annotate('', xy=(arrow_x_left_end, arrow_y), xytext=(arrow_x_left_start, arrow_y), arrowprops=dict(facecolor='black', edgecolor='black', shrink=0.01, width=2, headwidth=8))
plt.text(arrow_x_left_end, arrow_y+0.1, r'$\overline{f^M} > \overline{f^F}$', color='black', fontsize=13, va='bottom', ha='left')
plt.annotate('', xy=(arrow_x_right_end, arrow_y), xytext=(arrow_x_right_start, arrow_y), arrowprops=dict(facecolor='black', edgecolor='black', shrink=0.01, width=2, headwidth=8))
plt.text(arrow_x_right_end, arrow_y+0.1, r'$\overline{f^M} < \overline{f^F}$', color='black', fontsize=13, va='bottom', ha='right')

# Add vertical arrow above blue hline and annotate
arrow_x = 0.05
arrow_y_start = 1.05
arrow_y_end = 1.5
plt.annotate('', xy=(arrow_x, arrow_y_end), xytext=(arrow_x, arrow_y_start), arrowprops=dict(facecolor='black', edgecolor='black', shrink=0.01, width=4, headwidth=8))
#plt.text(arrow_x+0.05, arrow_y_end-(arrow_y_end-arrow_y_start)+0.05, "Decreasing number GS", fontsize=10, va='bottom', ha='left')
plt.text(arrow_x+0.05, arrow_y_end-(arrow_y_end-arrow_y_start)+0.05, "Уменьшение числа РС", fontsize=10, va='bottom', ha='left')

# Add downward red arrow and text below red hline on right side
arrow_x_r = 0.05
arrow_y_r_start = 0.95
arrow_y_r_end = 0.5
plt.annotate('', xy=(arrow_x_r, arrow_y_r_end), xytext=(arrow_x_r, arrow_y_r_start), arrowprops=dict(facecolor='black', edgecolor='black', shrink=0.01, width=4, headwidth=8))
#plt.text(arrow_x_r+0.05, arrow_y_r_end-(arrow_y_r_end-arrow_y_r_start)-0.05, "Increasing \nnumber \nGS", fontsize=10, va='top', ha='left')
plt.text(arrow_x_r+0.05, arrow_y_r_end-(arrow_y_r_end-arrow_y_r_start)-0.05, "Увеличение \nчисла \nРС", fontsize=10, va='top', ha='left')


plt.xlim(0.0, 2.0)
plt.ylim(0, 2)
#plt.tight_layout()
plt.savefig('fig_5_ru.png', bbox_inches='tight', dpi=1000)
plt.show()