# Contextlib Decorators

import os
from contextlib import contextmanager, suppress


# Generator-based context manager
print("=== Generator Timer ===")

@contextmanager
def timer(label):
  import time
  start = time.time()
  print(f"  {label}: started")
  yield start
  elapsed = time.time() - start
  print(f"  {label}: {elapsed:.4f}s")


with timer("Loop") as t:
  total = sum(range(500_000))
  print(f"  Sum: {total}")



# Change directory context manager
print("\n=== Change Directory ===")

@contextmanager
def change_dir(path):
  old = os.getcwd()
  os.chdir(path)
  print(f"  Changed to: {os.getcwd()}")
  yield
  os.chdir(old)
  print(f"  Restored to: {old}")


with change_dir("/tmp"):
  files = os.listdir(".")
  print(f"  Files: {len(files)}")



# Multiple context managers
print("\n=== Multiple Managers ===")

with timer("Outer"):
  with timer("Inner"):
    total = sum(range(100_000))
    print(f"  Sum: {total}")



# Suppress exceptions
print("\n=== Suppress ===")

with suppress(FileNotFoundError):
  with open("missing_file.txt") as f:
    data = f.read()

print("  FileNotFoundError suppressed")

with suppress(KeyError, IndexError):
  d = {"a": 1}
  val = d["missing"]

print("  KeyError suppressed")
