// Implementation and Time analysis of factorial program using
// iterative and recursive method

#include <stdio.h>

// Recursive method
unsigned long long factorialRecursive(int n)
{
    if (n == 0 || n == 1)
        return 1;

    return n * factorialRecursive(n - 1);
}

// Iterative method
unsigned long long factorialIterative(int n)
{
    unsigned long long fact = 1;

    for (int i = 1; i <= n; i++)
    {
        fact = fact * i;
    }

    return fact;
}

int main()
{
    int n;

    printf("Enter a number: ");
    scanf("%d", &n);

    if (n < 0)
    {
        printf("Factorial is not defined for negative numbers.\n");
    }
    else
    {
        // Iterative result
        printf("\nUsing Iterative Method:\n");
        printf("Factorial of %d = %llu\n",
               n, factorialIterative(n));

        // Recursive result
        printf("\nUsing Recursive Method:\n");
        printf("Factorial of %d = %llu\n",
               n, factorialRecursive(n));
    }

    return 0;
}