# Edit Distance (Levenshtein) Visualizer

![Python](https://img.shields.io/badge/python-3.x-blue.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

A simple desktop application built with Python and Tkinter to visualize the **Edit Distance** algorithm. This tool generates the dynamic programming matrix used to calculate the minimum number of edits (insertions, deletions, and substitutions) required to transform one string into another.

!_(It's highly recommended to add a screenshot or an animated GIF of your application here. You can name it `demo.gif` and place it in an `assets/` folder.)_

---

### Table of Contents

- [What is Edit Distance?](#what-is-edit-distance)
- [Why is it Useful?](#why-is-it-useful)
- [How to Use](#how-to-use)
- [The Algorithm Explained](#the-algorithm-explained)

---

### What is Edit Distance?

**Minimum Edit Distance** is a way to quantify how dissimilar two strings are. It is defined as the minimum number of single-character edits required to change one string into the other. There are three types of edits:

1.  **Insertion**: Adding a character to a string.
2.  **Deletion**: Removing a character from a string.
3.  **Substitution**: Replacing one character with another.

The algorithm implemented here is often called **Levenshtein Distance**, where the cost of each of these three operations is 1.

---

### Why is it Useful?

Calculating the similarity between strings has a wide range of practical applications across various fields.

#### Spell Correction and Search

- **Error Correction**: When you type "graffe," a search engine can determine that "giraffe" has a very small edit distance and suggest it as the correct spelling.
- **Autocomplete**: Suggests relevant completions for queries by finding words with a small distance to the typed prefix.
- **Fuzzy Matching**: Finds non-exact but similar matches in a database, improving information retrieval.

#### Computational Biology

- **Sequence Alignment**: Edit distance is fundamental in bioinformatics for aligning DNA or nucleotide sequences to find similarities, which can indicate evolutionary relationships or functional properties.

#### Natural Language Processing (NLP)

- **Evaluating Machine Translation & Speech Recognition**: The distance between a machine-generated translation and a human reference translation can be used to score the system's accuracy.
- **Named Entity Recognition**: Helps identify when entities like "IBM Inc." and "IBM" refer to the same thing in a text.

---

### How to Use

To run this visualizer on your local machine:

1.  **Clone the repository:**

    ```bash
    git clone [https://github.com/YourUsername/edit-distance-visualizer.git](https://github.com/YourUsername/edit-distance-visualizer.git)
    cd edit-distance-visualizer
    ```

2.  **Run the Python script:**
    (Python 3 and Tkinter are required, which are typically included in standard Python installations.)

    ```bash
    python editDistance.py
    ```

3.  **Use the application:**
    - Enter your desired "Word 1" and "Word 2" into the input fields.
    - Click the "Compute" button.
    - The grid will populate, showing the calculated edit distance at each step. The final answer is highlighted in the bottom-right cell.

---

### The Algorithm Explained

This tool uses **Dynamic Programming** to solve the minimum edit distance problem efficiently. Searching for the right sequence of edits naively would be computationally massive. Dynamic programming avoids re-calculating the same subproblems by storing their results in a grid.

The value `D(i, j)` in the grid represents the minimum edit distance between the first `i` characters of the source string and the first `j` characters of the target string. Each cell `D(i, j)` is calculated by taking the minimum of the three operations:

- **Deletion**: `D(i-1, j) + 1`
- **Insertion**: `D(i, j-1) + 1`
- **Substitution**: `D(i-1, j-1) + cost`, where `cost` is 0 if the characters are the same, and 1 otherwise.

The final value, `D(n, m)` (where `n` and `m` are the lengths of the strings), is the minimum edit distance between the two full strings.
