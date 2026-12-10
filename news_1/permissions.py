from django.contrib.auth.views import redirect_to_login
from django.core.exceptions import PermissionDenied

def custom_login_require(func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())
        return func(request, *args, **kwargs)
    return wrapper

def custom_permission_required(res_permission:list):
    def has_permission(views_func):
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated():
                return redirect_to_login(request.get_full_path())
            if request.user.is_superuser:
                return views_func(request, *args, **kwargs)
            user_permissions = [perm.codename for perm in request.user.user_permissions.all()]
            for r in res_permission:
                if not r in user_permissions:
                    raise PermissionDenied
                return views_func(request, *args, **kwargs)
            return wrapper
        return has_permission
                    
            
            