"""Restrict the render API to its configured LAN and project networks."""
import ipaddress
import os
from urllib.parse import urlsplit

from aiohttp import web


def create_access_middleware():
    networks = tuple(
        ipaddress.ip_network(value.strip())
        for value in os.environ['COMFY_ALLOWED_NETS'].split(',')
        if value.strip()
    )
    proxy = os.environ.get('COMFY_TRUSTED_PROXY')

    def allowed(peer):
        try:
            address = ipaddress.ip_address(peer)
        except ValueError:
            return False
        return any(address in network for network in networks)

    @web.middleware
    async def restrict_access(request, handler):
        peer = request.remote
        if not peer or not allowed(peer):
            raise web.HTTPForbidden()
        forwarded = request.headers.get('X-Forwarded-For')
        if forwarded and peer == proxy and not allowed(forwarded.rsplit(',', 1)[-1].strip()):
            raise web.HTTPForbidden()
        if request.headers.get('Sec-Fetch-Site') == 'cross-site':
            raise web.HTTPForbidden()
        origin = request.headers.get('Origin')
        if origin is not None:
            try:
                parsed = urlsplit(origin)
                valid = (parsed.scheme in {'http', 'https'}
                         and parsed.netloc.casefold() == request.host.casefold())
            except ValueError:
                valid = False
            if not valid:
                raise web.HTTPForbidden()
        return await handler(request)

    return restrict_access
