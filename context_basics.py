# Context Manager Basics

import time

# File context manager
print("=== File Context Manager ===")

with open("sample.txt", "w") as f:
  f.write("Hello from context manager!\n")
  f.write("File closes automatically.\n")

with open("sample.txt", "r") as f:
  content = f.read()
  print(f"  {content.strip()}")


# Timer context manager
print("\n=== Timer Context Manager ===")

class Timer:
  def __enter__(self):
    self.start = time.time()
    print("  Timer started")
    return self

  def __exit__(self, exc_type, exc_val, exc_tb):
    elapsed = time.time() - self.start
    print(f"  Elapsed: {elapsed:.4f}s")
    return False


with Timer() as t:
  total = sum(range(1_000_000))
  print(f"  Sum: {total}")



# Error handling in __exit__
print("\n=== Error Handling ===")

class SafeDiv:
  def __enter__(self):
    print("  SafeDiv entered")
    return self

  def __exit__(self, exc_type, exc_val, exc_tb):
    if exc_type is ZeroDivisionError:
      print(f"  Caught: {exc_val}")
      return True
    return False


with SafeDiv():
  result = 10 / 0
  print("This never runs")

print("  Program continues safely")
