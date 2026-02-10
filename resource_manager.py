# Resource Manager - Mini Project

from contextlib import contextmanager

# Database connection manager
@contextmanager
def database(name):
  print(f"  Connecting to {name}...")
  db = {"name": name, "connected": True}
  yield db
  db["connected"] = False
  print(f"  Disconnected from {name}")


# File logger manager
@contextmanager
def file_logger(filename):
  log = open(filename, "w")
  print(f"  Logger opened: {filename}")
  yield log
  log.close()
  print(f"  Logger closed: {filename}")


# Transaction manager
@contextmanager
def transaction(db):
  print(f"  Transaction started on {db['name']}")
  try:
    yield db
    print(f"  Transaction committed")
  except Exception as e:
    print(f"  Transaction rolled back: {e}")



# Step 1: Single resource
print("=== Single Resource ===")

with database("users.db") as db:
  print(f"  Using: {db['name']}")
  print(f"  Connected: {db['connected']}")



# Step 2: Nested resources
print("\n=== Nested Resources ===")

with database("app.db") as db:
  with file_logger("app.log") as log:
    log.write("Connected to database\n")
    print(f"  DB: {db['name']}, Log: app.log")



# Step 3: Transaction success
print("\n=== Transaction Success ===")

with database("shop.db") as db:
  with transaction(db):
    print(f"  Inserting order into {db['name']}")
    print(f"  Order saved successfully")



# Step 4: Transaction failure
print("\n=== Transaction Failure ===")

with database("shop.db") as db:
  with transaction(db):
    print(f"  Inserting bad data...")
    raise ValueError("Invalid price: -5")



# Step 5: Cleanup verification
print("\n=== Cleanup Verification ===")

ref = None
with database("test.db") as db:
  ref = db
  print(f"  Inside: connected={db['connected']}")

print(f"  Outside: connected={ref['connected']}")
