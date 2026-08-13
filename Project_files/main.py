import numpy as np
import pygame
from moving_ball_2d import MovingBall
from vector import Vector
from helper_methods import *
from watson_ficici_algorithm import *
from flocking import *

'''This module is for calling individual flocking experiments.
'''
#Uncomment and call each experiment as needed




## Run GA n times
def run_n_times(runs, iterations, popsize, get_img_func, run_ga_fun):  
    mona = convert_target_genes(get_img_func())
    runs = runs
    fits = []
    fits_pop = []
    for _ in range(runs):
        bestfits, bestfitspop, ch, avg = run_ga_fun(mona, iterations, popsize)
        fits.append(bestfits)
        fits_pop.append(bestfitspop)
    return fits, fits_pop, ch, avg


### CALL 2 RUNS ON 400 ITERATIONS

# Run and save results
# bestfits, bestfitspop, ch = run_n_times(2, 4000, 100, get_image, run_game)

# np.save('fits_4000.npy', bestfits)
# np.save('fitspop_4000.npy', bestfitspop)

# # Load saved data (optional)
# bestfits = np.load('fits_4000.npy')
# bestfitspop = np.load('fitspop_4000.npy')

# #print(ch)

# # # Getting the image
# io.imshow(bestfitspop[-1][-1])
# #io.imsave('fitspop_4000.png', bestfitspop[-1][-1])
# io.show()

# # Getting the Graph
# results_df = make_df_from_results(bestfits, 2)
# maxGens = 4000
# a,b,c = make_quartiles(results_df)
# genNums = np.arange(maxGens)
# #print(a)

# plt.figure(figsize=(10, 6))
# #plt.plot(means)

# plt.fill_between(genNums,b,c, alpha=0.25, linewidth=0, color='#B22400')
# plt.plot(genNums,a,'r',label='Change over 400 iterations')

# # Graph Styling
# plt.title('Fitness Progress over 400 Iterations (2 Runs)')
# plt.xlabel('Iterations')
# plt.ylabel('Fitness')
# plt.legend()
# plt.grid(True)
# plt.savefig("fit_4000_plot.png") 

### RUN GA FOR 100 ITERATIONS (5 runs)

# bestfits, bestfitspop, ch = run_n_times(5, 100, 100, get_image, run_game)

# np.save('fits_100.npy', bestfits)
# np.save('fitspop_100.npy', bestfitspop)
# np.save('ch_100', ch)

# bestfits = np.load('fits_100.npy')
# bestfitspop = np.load('fitspop_100.npy')


# io.imshow(bestfitspop[-1][-1])
# io.show()

# results_df = make_df_from_results(bestfits, 5)
# maxGens = 100
# a,b,c = make_quartiles(results_df)
# genNums = np.arange(maxGens)


# plt.figure(figsize=(10, 6))


# plt.fill_between(genNums,b,c, alpha=0.25, linewidth=0, color='#B22400')
# plt.plot(genNums,a,'r',label='Fitness of the fittest individual at each timestep')

# plt.title('Fitness Progress over 100 Iterations (5 Runs)')
# plt.xlabel('Iterations')
# plt.ylabel('Fitness')
# plt.legend()
# plt.grid(True)
# plt.savefig("fit_100_plot.png") 

### RUN GA FOR 10000 ITERATIONS (2 runs)

# Run and save results
# bestfits, bestfitspop, ch = run_n_times(2, 10000, 100, get_image, run_game)

# np.save('fits_10k.npy', bestfits)
# np.save('fitspop_10k.npy', bestfitspop)
# np.save('ch_10k', ch)


# bestfits = np.load('fits_10k.npy')
# bestfitspop = np.load('fitspop_10k.npy')

# # io.imshow(bestfitspop[-1][-1])
# # io.show()

# results_df = make_df_from_results(bestfits, 2)
# maxGens = 10000
# a,b,c = make_quartiles(results_df)
# genNums = np.arange(maxGens)

# plt.figure(figsize=(10, 6))

# plt.fill_between(genNums,b,c, alpha=0.25, linewidth=0, color='#B22400')
# plt.plot(genNums,a,'r',label='Fitness of the fittest individual at each timestep')

# plt.title('Fitness Progress over 10000 Iterations (2 Runs)')
# plt.xlabel('Iterations')
# plt.ylabel('Fitness')
# plt.legend()
# plt.grid(True)
# plt.savefig("fit_10k_plot.png") 



### RUN GA FOR 5000 ITERATIONS (2 runs), popsize = 50




# bestfits, bestfitspop, ch, avg = run_n_times(2, 5000, 50, get_image, run_game)

# np.save('fits_5k.npy', bestfits)
# np.save('fitspop_5k.npy', bestfitspop)
# np.save('ch_5k', ch)
# np.save('avg_5k', avg)


# bestfits = np.load('fits_5k.npy')
# bestfitspop = np.load('fitspop_5k.npy')


# io.imshow(bestfitspop[-1][-1])
# io.show()

# results_df = make_df_from_results(bestfits, 2)
# maxGens = 5000
# a,b,c = make_quartiles(results_df)
# genNums = np.arange(maxGens)

# plt.figure(figsize=(10, 6))

# plt.fill_between(genNums,b,c, alpha=0.25, linewidth=0, color='#B22400')
# plt.plot(genNums,a,'r',label='Fitness of the fittest individual at each timestep')

# plt.title('Fitness Progress over 5000 Iterations (2 Runs)')
# plt.xlabel('Iterations')
# plt.ylabel('Fitness')
# plt.legend()
# plt.grid(True)
# plt.savefig("fit_5k_plot.png") 

# ### RUN GA FOR 5000 ITERATIONS (2 runs), popsize = 50, img_size = 40 by 40




# bestfits, bestfitspop, ch, avg = run_n_times(2, 5000, 50, get_image_40, run_game)

# np.save('fits_5k_40x40.npy', bestfits)
# np.save('fitspop_5k_40x40.npy', bestfitspop)
# np.save('ch_5k_40x40', ch)
# np.save('avg_5k_40x40', avg)


# bestfits = np.load('fits_5k_40x40.npy')
# bestfitspop = np.load('fitspop_5k_40x40.npy')


# io.imshow(bestfitspop[-1][-1])
# io.show()

# results_df = make_df_from_results(bestfits, 2)
# maxGens = 5000
# a,b,c = make_quartiles(results_df)
# genNums = np.arange(maxGens)

# plt.figure(figsize=(10, 6))

# plt.fill_between(genNums,b,c, alpha=0.25, linewidth=0, color='#B22400')
# plt.plot(genNums,a,'r',label='Fitness of the fittest individual at each timestep')

# plt.title('Fitness Progress over 5000 Iterations (2 Runs)')
# plt.xlabel('Iterations')
# plt.ylabel('Fitness')
# plt.legend()
# plt.grid(True)
# plt.savefig("fit_5k_40x40_plot.png") 

# ### RUN GA FOR 5000 ITERATIONS (2 runs), popsize = 50, img_size = 40 by 40




# bestfits, bestfitspop, ch, avg = run_n_times(2, 5000, 50, get_image_40, run_game_fast)

# np.save('fits_5k_40x40_fast.npy', bestfits)
# np.save('fitspop_5k_40x40_fast.npy', bestfitspop)
# np.save('ch_5k_40x40_fast', ch)
# np.save('avg_5k_40x40_fast', avg)


# bestfits = np.load('fits_5k_40x40_fast.npy')
# bestfitspop = np.load('fitspop_5k_40x40_fast.npy')


# io.imshow(bestfitspop[-1][-1])
# io.show()

# results_df = make_df_from_results(bestfits, 2)
# maxGens = 5000
# a,b,c = make_quartiles(results_df)
# genNums = np.arange(maxGens)

# plt.figure(figsize=(10, 6))

# plt.fill_between(genNums,b,c, alpha=0.25, linewidth=0, color='#B22400')
# plt.plot(genNums,a,'r',label='Fitness of the fittest individual at each timestep')

# plt.title('Fitness Progress over 5000 Iterations (2 Runs)')
# plt.xlabel('Iterations')
# plt.ylabel('Fitness')
# plt.legend()
# plt.grid(True)
# plt.savefig("fit_5k_40x40_fast_plot.png") 


# ### RUN GA FOR 7000 ITERATIONS (2 runs), popsize = 150, img_size = 40 by 40

bestfits, bestfitspop, ch, avg = run_n_times(2, 7000, 100, get_image_40, run_game)

np.save('fits_7k_40x40.npy', bestfits)
np.save('fitspop_7k_40x40.npy', bestfitspop)
np.save('ch_7k_40x40', ch)
#np.save('avg_7k_40x40_fast', avg)


bestfits1 = np.load('fits_7k_40x40.npy')
bestfitspop1 = np.load('fitspop_7k_40x40.npy')
ch1 = np.load('ch_7k_40x40.npy')


io.imshow(bestfitspop[-1][-1])
io.show()

### RUN GA FOR 7000 ITERATIONS (2 runs), popsize = 150, img_size = 40 by 40, Increase Max Speed and Max Acceleration 100.0 to 1000.0 and to 500.0 to 1000.0 respectively


bestfits, bestfitspop, ch, avg = run_n_times(2, 7000, 100, get_image_40, run_game_fast)

np.save('fits_7k_40x40_fast.npy', bestfits)
np.save('fitspop_7k_40x40_fast.npy', bestfitspop)
np.save('ch_7k_40x40_fast', ch)


io.imshow(bestfitspop[-1][-1])
io.show()


#### LOAD RESULTS OF BOTH AND MAKE A GRAPH

bestfits1 = np.load('fits_7k_40x40.npy')
bestfitspop1 = np.load('fitspop_7k_40x40.npy')
ch1 = np.load('ch_7k_40x40.npy')

bestfits2 = np.load('fits_7k_40x40_fast.npy')
bestfitspop2 = np.load('fitspop_7k_40x40_fast.npy')
ch2 = np.load('ch_7k_40x40_fast.npy')

results1 = make_df_from_results(bestfits1, 2)
results2 = make_df_from_results(bestfits2, 2)


maxGens = 7000
a1,b1,c1 = make_quartiles(results1)
a2,b2,c2 = make_quartiles(results2)
genNums = np.arange(maxGens)

plt.figure(figsize=(10, 6))

plt.fill_between(genNums,b1,c1, alpha=0.25, linewidth=0, color='#B22400')
plt.fill_between(genNums,b2,c2, alpha=0.25, linewidth=0, color='#006BB2')
plt.plot(genNums,a1,'r',label='No Changes to additional Parameters')
plt.plot(genNums,a2,'b', label='Adjusted Maximum Speed and Maximum Acceleration')

# Graph Styling
plt.title('Fitness Progress over 7000 Iterations (2 Runs)')
plt.xlabel('Iterations')
plt.ylabel('Fitness')
plt.legend()
plt.grid(True)
plt.savefig("fit_7k_40x40_plot.png") 

### RUN GA FOR 7000 ITERATIONS (2 runs), popsize = 150, img_size = 40 by 40, change energy level variables

# bestfits, bestfitspop, ch, avg = run_n_times(2, 7000, 100, get_image_40, run_game_enrg)

# np.save('fits_7k_40x40_enrg.npy', bestfits)
# np.save('fitspop_7k_40x40_enrg.npy', bestfitspop)
# np.save('ch_7k_40x40_enrg', ch)

# io.imshow(bestfitspop[-1][-1])
# io.show()
