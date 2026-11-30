# Heap Sort in C

## 📌 Introduction

This project is a simple implementation of the **Heap Sort algorithm in C programming language**.

The program takes an array of integers from the user and sorts the elements in **ascending order** using the Heap Sort technique.

Heap Sort is a comparison-based sorting algorithm that uses a **Binary Heap** data structure. In this program, a **Max Heap** is used to arrange the elements.

---

## 🎯 Objective

The main objective of this program is to:

- Implement Heap Sort using C.
- Understand how a Max Heap works.
- Sort an array in ascending order.
- Understand the use of the `heapify()` function.
- Analyze the time and space complexity of Heap Sort.

---

## ⚙️ How the Program Works

The program works in two main steps:

### 1. Build a Max Heap

First, the given array is converted into a Max Heap.

In a Max Heap:

- The parent node is greater than or equal to its children.
- The largest element is always present at the root (`a[0]`).

The program uses the `heapify()` function to maintain the Max Heap property.

### 2. Sort the Array

After creating the Max Heap:

1. The largest element is present at the first position.
2. The largest element is swapped with the last unsorted element.
3. The heap size is reduced.
4. `heapify()` is called again to restore the Max Heap.
5. This process continues until the complete array is sorted.

---

## 🧩 Functions Used

### `heapify()`

## 📝 Conclusion

This program is a simple implementation of the **Heap Sort algorithm in C**. It uses a **Max Heap** to arrange the elements and then places the largest elements in their correct positions one by one.

The program has a time complexity of **O(n log n)** in the best, average, and worst cases. It sorts the elements within the same array, so no extra array is required.

Overall, this program helps in understanding **Heap Sort, Max Heap, recursion, array operations, and time and space complexity** in a simple and practical way.

```c
void heapify(int a[], int n, int i)


