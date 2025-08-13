# import threading

# _user = threading.local()

# def get_current_user():
#     return getattr(_user, 'value', None)

# def set_current_user(user):
#     _user.value = user
import threading

_local = threading.local()

class CurrentUserMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        _local.user = request.user if request.user.is_authenticated else None
        response = self.get_response(request)
        return response

def get_current_user():
    return getattr(_local, 'user', None)
