# Parallel Matrix Multiplication Using Python Multiprocessing

## Overview

This project demonstrates a simple implementation of Parallel Computing using Python Multiprocessing.

The program performs matrix multiplication by distributing row calculations across multiple processes. Each process computes one row of the resulting matrix in parallel.

---

## Objective

* Understand the concept of Parallel Computing.
* Implement matrix multiplication using multiprocessing.
* Observe how computational tasks can be divided among multiple processes.

---

## Technologies

* Python 3
* NumPy
* Multiprocessing

---

## How It Works

The multiplication of two matrices is divided into smaller tasks.

Each worker process is responsible for calculating one row of the resulting matrix.

After all workers finish their computation, the results are combined into a final matrix.

---

## Requirements

Install NumPy:

```bash
pip install numpy
```

---

## Run Program

```bash
python index.py
```

---

## Example Output

The program displays:

* Matrix A
* Matrix B
* Result Matrix
* Execution Time

---

## Screenshot

Place your execution screenshot in:

```text
screenshots/output.png
```

Then GitHub will display it below:

![Program Output](screenshots/output.png)

---

## Conclusion

Parallel Computing allows computational workloads to be distributed among multiple processes. In this project, matrix multiplication is performed in parallel, demonstrating how tasks can be executed simultaneously to improve computational efficiency.
