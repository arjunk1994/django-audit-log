VERSION = (0, 8, 0, 'final')
default_app_config = "audit_log.apps.AuditLogConfig"

if VERSION[-1] != "final": # pragma: no cover
    __version__ = '.'.join(map(str, VERSION))
else: # pragma: no cover
    __version__ = '.'.join(map(str, VERSION[:-1]))
