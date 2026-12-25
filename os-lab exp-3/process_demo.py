import os
import sys

def main():
    print("Parent PID:", os.getpid())

    try:
        pid = os.fork()
    except OSError as error:
        print("Fork failed:", error)
        return

    if pid == 0:
        print("Child PID:", os.getpid())
        print("Parent PID:", os.getppid())
        os._exit(0)
    else:
        print("Child process created:", pid)
        os.wait()

if __name__ == "__main__":
    main()