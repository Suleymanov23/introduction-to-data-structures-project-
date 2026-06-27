# Python Fundamentals: Core Data Structures & Methods

Welcome to my first Python project! 🚀 This repository contains a collection of fundamental Python exercises designed to demonstrate core programming concepts, data structures, and built-in methods. 

The primary goal of this project is to practice data manipulation using strings, numbers, lists, dictionaries, tuples, and built-in functions.

---

## 📌 Project Overview

This script covers **21 essential tasks** broken down into the following Python concepts:
* **Data Types & Type Casting:** Working with `int`, `float`, and conversions.
* **String Manipulation:** Methods like `.upper()`, `.lower()`, `.replace()`, `.split()`, `.title()`, slicing, and formatting (both `.format()` and `f-strings`).
* **Lists:** Indexing, appending elements, sorting, extending, and basic element removal using `.pop()`.
* **Dictionaries:** Accessing keys/values, adding/deleting elements, dictionary loops, and the `.get()` method.
* **Tuples & Sets:** Handling immutable sequences and type conversions between tuples and lists.
* **Built-in Functions:** Leveraging functions like `len()`, `type()`, and `zip()`.

---

## 💻 Code Structure & Examples

Here is a quick look at how the code is structured and implemented using core features from the project:

### 1. Dictionary Iteration & Aggregation
Using a `for` loop to dynamically iterate through dictionary values and calculate the total sum:
```python
# Summing up numerical data stored inside dictionary values using loops
prices = {"apple": 5, "banana": 3}
total_revenue = 0

for price in prices.values():
    total_revenue += price

# Adding a new element to the list and calculating its dynamic length
rengler = ["qırmızı", "yaşıl"]

rengler.append('yeni element')
print(rengler)     # Output: ["qırmızı", "yaşıl", "yeni element"]
print(len(rengler)) # Output: 3
