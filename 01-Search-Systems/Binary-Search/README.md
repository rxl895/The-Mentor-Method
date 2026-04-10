---
slug: /binary-search
title: Binary Search Mastery
sidebar_label: 01. Binary Search
---

# Binary Search Mastery

Welcome to the first module of The Mentor Method.

## UMPIRE Method
* **U**nderstand: Sorted array, target value.
* **M**atch: Divide and conquer.
* **P**lan: Left and right pointers...

```zsh
# Your Python code here

# 🔍 Binary Search Mastery

Binary Search is the gold standard for searching sorted datasets. It represents the jump from "Linear Thinking" ($O(n)$) to "Logarithmic Efficiency" ($O(\log n)$).

## 💡 The Analogy
Imagine you are looking for a word in a 1,000-page physical dictionary. You don't start at page 1 (Linear). You open to the middle. If the word is "later" in the alphabet, you ignore the first 500 pages forever. You just turned a 1,000-page problem into a 500-page problem in **one second**.

---

## 🏛️ The UMPIRE Walkthrough

### 1. Understand
- **Input:** A **sorted** array of integers and a target value.
- **Output:** The index of the target, or `-1` if not found.
- **Constraint:** Must run in $O(\log n)$ time.

### 2. Match
This is a **Decrease and Conquer** pattern. Since the input is sorted, we can eliminate half of the search space at every step.

### 3. Plan (The Logic)
1. Initialize two pointers: `left` at index 0, `right` at the last index.
2. While `left <= right`:
   - Calculate the `mid` point.
   - If `mid` is the target, **Success!**
   - If `target` is greater than `mid`, discard the left half (`left = mid + 1`).
   - If `target` is smaller than `mid`, discard the right half (`right = mid - 1`).

### 4. Implement
> See [solution.py](./solution.py) for the clean implementation.

### 5. Review & Evaluate
- **Time Complexity:** $O(\log n)$ because we divide the input by 2 each time.
- **Space Complexity:** $O(1)$ because we only use a few integer variables regardless of input size.

---

## ⚠️ The "Mentor" Tip: Integer Overflow
In many languages (like Java or C++), calculating `mid = (left + right) // 2` can cause an **integer overflow** if the sum is too large. 
**The Pro Fix:** Use `mid = left + (right - left) // 2`.