import time, functools

def speed_calc_decorator(function):
    """Course exercise: measure and print how long a function takes."""
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        start=time.time(); result=function(*args, **kwargs); end=time.time()
        print(f"{function.__name__} run speed: {end-start:.4f}s"); return result
    return wrapper

def delay_decorator(delay_seconds=1):
    """Advanced decorator factory: takes an argument."""
    def decorator(function):
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            time.sleep(delay_seconds); return function(*args, **kwargs)
        return wrapper
    return decorator

def logged_decorator(function):
    """Advanced decorator example from the course (decorator with args/kwargs)."""
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        print(f"You called {function.__name__}{args}")
        result=function(*args, **kwargs)
        print(f"It returned: {result}"); return result
    return wrapper
