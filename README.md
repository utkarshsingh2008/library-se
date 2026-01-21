
#  Library Book Management System

**CS2042 – Software Engineering (Agile + Git + Unit Testing)**



## Project Overview

This project implements a **Library Book Management System** using **Python** following a **three-sprint Agile development process**.
It supports book registration, borrowing/returning books, and generating a library status report using **in-memory data structures only**.


## Technology Stack

* **Language:** Python 3
* **Testing Framework:** unittest
* **Version Control:** Git

## Project Structure

```
library-se/
├── src/
│   └── library.py
├── tests/
│   └── test_library.py
├── docs/
│   ├── USER_STORIES.md
│   └── TRACEABILITY.md
├── README.md
└── .gitignore
```


## Features (Sprint-wise)

### Sprint-1: Book Registration

* Add a book (Book ID, Title, Author)
* Prevent duplicate Book IDs
* **Tag:** v0.1

### Sprint-2: Borrow & Return

* Borrow a book
* Return a book
* Prevent borrowing of already borrowed books
* **Tag:** v0.2

###  Sprint-3: Library Report

* Generate a report showing:

  * Book ID
  * Title
  * Author
  * Status (Available / Borrowed)
* **Tag:** v0.3

---

## Running Unit Tests

Run all unit tests using:

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v



## Git Workflow Followed

* No direct commits to `main`
* Separate sprint branches:

  * `feature/sprint-1`
  * `feature/sprint-2`
  * `feature/sprint-3`
* Each sprint:

  * Implemented in its own branch
  * Merged into `main`
  * Tagged after merge (`v0.1`, `v0.2`, `v0.3`)
* Sprint-wise traceability maintained

---

## Important Documents

* **User Stories:** `docs/USER_STORIES.md`
* **Traceability Matrix:** `docs/TRACEABILITY.md`

---

## Git Tags

```bash
v0.1  → Sprint-1 completed
v0.2  → Sprint-2 completed
v0.3  → Sprint-3 completed
```



## Student Details

* **Name:** Utkarsh Singh
* **Course:** CS2042 – Software Engineering
* **Assignment:** SWE Task-1
## License

This project is developed for **academic purposes only**.

