from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from functools import wraps
def role_required(role):
    def decorators(view_func):
        @wraps(view_func)
        @login_required
        #@wraps(view_func)
        def wrapper(request, *args, **kwargs):

            if request.user.Role != role:
                raise PermissionDenied

            return view_func(request, *args, **kwargs)

        return wrapper
    return decorators
