#Question 1) Calculate the entropy for each of the five distributions given the probabilities of blue, red, and yellow.
import matplotlib.pyplot as plt
from math import log2

blueProb = [1/6, 1/3, 1/2, 2/3, 5/6]
redProb = [5/12, 2/6, 3/12, 1/6, 1/12]
yellowProb = [5/12, 2/6, 3/12, 1/6, 1/12]
ansE = []

for i in range(len(blueProb)):
    ans = (-1) * ( (blueProb[i] * log2(blueProb[i]) ) + ( redProb[i] * log2(redProb[i]) ) + ( yellowProb[i] * log2(yellowProb[i]) ) )
    ansE.append(ans)
    #print(ansE)
    print(f"H({i}) = {ans}")


plt.plot(blueProb, ansE, marker="o")
plt.grid()
plt.show()

#Question 2) A toy machine learning algorithm has 10 examples (0, 1, 2, ..., 9). Create a table of train and split for a 5-fold cross validation.

ex_set = [0,1,2,3,4,5,6,7,8,9]
folds = 5
fold_size = 2
"""
Fold 1:
    Test: [0,1]
    Train: [2,3,4,5,6,7,8,9]
Fold 2:
    Test: [2,3]
    Train: [0,1,4,5,6,7,8,9]
Fold 3:
    Test: [4, 5]
    Train: [0,1,2,3,6,7,8,9]
Fold 4:
    Test: [6,7]
    Train: [0,1,2,3,4,5,8,9]
Fold 5:
    Test: [8,9]
    Train: [0,1,2,3,4,5,6,7]
"""
