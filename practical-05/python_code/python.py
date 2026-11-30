# Implementation of a knapsack problem using dynamic 
# programming.

formula = max(m[i-1][j], m[i-1][j-weight[i]] + value[i])
max(m[1,5],m[1,5-3]+4)

# time complexity: O(n*W) where n is the number of items and W is the maximum weight of the knapsack.