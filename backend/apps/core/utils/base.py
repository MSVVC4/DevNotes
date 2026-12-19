from ipaddress import ip_address


def get_ip(request):
    # A local Django server has no trusted reverse proxy.
    try:
        return str(ip_address(request.META.get('REMOTE_ADDR')))
    except ValueError:
        return None
