# Django Signals & Custom Iterable Classes

A clean, production-ready Django project implementing demonstrations for core Django Signals properties and custom iterable Python classes.

## Features

1. **Django Signals Demonstrations**:
   * **Synchronicity Verification**: Proves that Django signals execute synchronously inside the caller's execution thread by default.
   * **Thread Mapping**: Shows that signals execute within the exact same thread context as the caller.
   * **Transaction Isolation**: Demonstrates that signal receivers share the caller's database transaction space, ensuring clean rollbacks if any exception occurs.
2. **Custom Iterable Rectangle Class**:
   * A Pythonic class initialized with `length` and `width`.
   * Fully supports custom dictionary-based iteration yielding `{'length': VALUE}` followed by `{'width': VALUE}`.

---

## Project Structure

```text
accuknox_project/
│
├── accuknox_project/           # Django settings & configuration
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── signals_demo/               # Core application logic
│   ├── management/
│   │   └── commands/
│   │       └── run_demos.py    # Custom command to run all test cases
│   ├── migrations/
│   ├── models.py               # Simple database model for signal triggers
│   ├── rectangle.py            # Custom iterable Rectangle class
│   ├── signals.py              # Registered Django signal receivers
│   └── apps.py                 # App configuration registering the signals
│
├── .gitignore                  # Git ignore policies
├── README.md                   # Project documentation
└── manage.py                   # Django manager entry point
```

---

## Installation & Setup

Follow these steps to run the project locally:

### 1. Clone the repository and navigate to the directory
```bash
cd accuknox_project
```

### 2. Install Django
```bash
pip install django
```

### 3. Run Database Migrations
Initialize the local SQLite database and apply default app migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

---

## Running the Demonstrations

Execute the custom Django command to run both the Signals demonstrations and the Custom Class iteration:

```bash
python manage.py run_demos
```

### Expected Output
```text
============================================================
1. Testing Signal Synchronicity
============================================================
[Main] Triggering save at 21:04:57
  [Receiver 1] Started processing at 21:04:57
  [Receiver 1] Finished processing at 21:04:58
[Main] Save returned at 21:04:58 (took 1.01s)
SUCCESS: Caller blocked during execution. Signals are synchronous.

============================================================
2. Testing Signal Threading
============================================================
[Main] Caller thread: 5180
  [Receiver 2] Executing in thread: 5180
[Main] Signal handler thread: 5180
SUCCESS: Thread IDs match. Signals run in the same thread.

============================================================
3. Testing Signal Transactions
============================================================
[Main] Database count before save: 3
  [Receiver 3] Raising exception to test transaction rollback
[Main] Caught expected exception: Triggered database rollback from signal handler
[Main] Database count after save: 3
SUCCESS: Database changes rolled back. Signals share the caller transaction.

============================================================
4. Testing Custom Rectangle Class Iteration
============================================================
Created Rectangle(length=5, width=3)
Iterating over instance:
  {'length': 5}
  {'width': 3}
SUCCESS: Custom iteration works correctly.
```

---

## Technical Details

### Django Signals
* **Synchronous**: Django signals trigger sequentially and block execution until all receivers complete. We prove this by putting the receiver to sleep for `1s` and showing that the caller waits.
* **Same Thread**: Signals are executed on the synchronous stack inside the main operating system thread. We prove this by demonstrating matching thread IDs returned by `threading.get_ident()`.
* **Same Transaction**: Signal execution is encapsulated within the active transaction scope. Raising an exception anywhere in a post-save signal rolls back all database insertions initiated by the caller.

### Custom Iterators
The `Rectangle` class implements standard `__iter__` functionality yielding specific structural outputs when consumed by iterable statements like `for` loops or generator statements.
