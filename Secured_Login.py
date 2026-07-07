import time
import functools
def req_auth(func):
        @functools.wraps(func)
        def wrapper(*args,**kwargs):
            user = args[0]
            if not user.is_authenticated:
                print(f"[AUTH] Access denied — {user.username} is not logged in")
                return 
            return func(*args,**kwargs)
        return wrapper  

def timer(func): 
     @functools.wraps(func)
     def wrapper(*args,**kwargs):
          start=time.perf_counter()
          result=func(*args,**kwargs)
          end=time.perf_counter() 
          diff=end - start
          print(f"[TIMER] {func.__name__} took {diff:.9f} seconds")
          return result
     return wrapper

def log_action(func):
     @functools.wraps(func)
     def wrapper(*args,**kwargs):
          user = args[0]
          print(f"[LOG] {func.__name__} called by {user.username}")
          return func(*args,**kwargs)
     return wrapper
     

class User:
    def __init__ (self,username,role):
        self.role=role
        self.username=username
        self.is_authenticated=False
        
    def login(self):
        self.is_authenticated=True
        
    def logout(self):
        self.is_authenticated=False

@log_action
@timer
@req_auth
def view_dashboard(user):
    print(f"Welcome to the dashboard, {user.username}")

@log_action
@timer
@req_auth
def view_logs(user):
    print(f"Showing logs for {user.username}")

@log_action
@timer
@req_auth
def change_password(user, new_password):
    print(f"Password changed to {new_password} for {user.username}")

ram = User("Ram", "user")

# test 1 — not logged in
view_dashboard(ram)

# test 2 — log in
ram.login()
view_dashboard(ram)

# test 3 — extra argument
change_password(ram, "newpass123")

# test 4 — log out
ram.logout()
view_logs(ram)    