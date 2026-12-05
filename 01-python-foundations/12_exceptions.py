# PYTHON FOUNDATIONS — 12: EXCEPTION HANDLING
# Concepts:
# - try contains code that may raise an exception.
# - except handles a particular error, such as ValueError or ZeroDivisionError.
# - else runs only when the try block completes without an exception.
# - finally runs whether an exception occurred or not; useful for cleanup.
# Learning note: Catch specific exceptions where possible. Avoid a bare except,
# which can hide programming errors and catch exceptions you did not intend.

# EXCEPTION HANDLING: TRY, EXCEPT, ELSE, AND FINALLY
# Original practice examples follow.

    x=int(input("enter x:"))
    ans=10/x
except ZeroDivisionError:
    print("num can't be divided by zero ")
else:
    print(f"Ans is {ans}")
finally:
    print("end of the code")
try:
    x=int(input("enter value of x: "))
    ans=10/x
except ZeroDivisionError:
    print("num can't be divided by zero.")
except ValueError:
    print("num can't be in string format.")
else:
    print(f"Ans is {ans}")
finally:
    print("end of the code")
squares=[]
