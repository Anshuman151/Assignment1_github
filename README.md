[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/3kMgX_QI)
# Repository Guidelines

Welcome! Please read this document carefully before making any changes to the repository.  
Following these rules is **essential** to ensure that your submission is properly evaluated and feedback is provided.

---

## Do Not Modify These Folders

The following folders **must not be changed** under any circumstances:

- `.github/`
- `original_scaffolds/`
- `tests/`

> ⚠️ **Important:** If any of the above folders (or their contents) are modified, **no feedback will be given** for your submission.

---

## Where to Implement Your Code

You may **only** write or modify code in the files **explicitly mentioned** in the assignment PDF.  
Within those files, you should only edit code in the spaces marked by the following TODO comments:

```python
### TODO: BEGIN: Add/Change code below

# Your implementation here

### TODO: END: Add/Change code above
```

These markers define where your code should go.
Our tests will verify that your changes are only within these regions.

> ⚠️ If your changes go outside these regions, the automated scaffold tests will fail, and feedback will not be provided.

## Dependencies and Requirements

GitHub workflows automatically install required libraries from the `requirements.txt` file located in the repository root.

If your code depends on **third-party libraries** (e.g., `numpy`, `pandas`, etc.), make sure to **add them** to `requirements.txt`.

**Do NOT** include **built-in libraries** (e.g., `argparse`, `sys`, `os`, etc.) in `requirements.txt`. You can see the list of built-in libraries in [here](https://docs.python.org/3/library/)

To install scaffold dependencies locally, run:

```bash
pip install -r requirements.txt
```

## Running Tests Locally

A collection of tests is provided in the `tests/` folder.
These tests can give you early feedback on how well your implementation works.

To run all of the tests yourself, use:

```bash
pytest
```

Run this command from the **root of the repository**.

For additional options, flags, and ways to run the tests, check the [pytest documentation](https://docs.pytest.org/en/6.2.x/usage.html).

As an example, you can run only the tests for question 1_2a, you can run the following command:

```bash
pytest tests/1_2a
```

## Overall Workflow

Here’s the recommended workflow for completing your assignments:

1. **Join the class and pull the repository**  
   Clone your repository to your local machine.

2. **Read the problem set**  
   Understand the tasks before starting to code.

3. **Implement your solutions**  
   Work only in the files and regions allowed by the assignment instructions.

4. **Run tests locally for feedback**  
   Use `pytest` from the root of the repository to check your implementation.  
   These tests can help you identify issues before submitting.  
   Passing all tests does **not** guarantee a fully correct solution — feedback will still be provided.

5. **Update `requirements.txt`**  
   Add any third-party libraries your solution depends on before pushing to GitHub.

6. **Push your code to GitHub**  
   GitHub workflows will automatically run tests on your submission.

7. **Check test results**  
   If all tests except the multiprocessing speedup tests pass, your work is considered done.  
   **Note:** Multiprocessing speedup tests may fail on GitHub due to limited CPU cores, but they should work on your local machine and our grading cluster.
