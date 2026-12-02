"""Hub (WSB_HUB=1) interpreter start hook: on PYTHONPATH via env.sh, so every wsbench process and its
`sys.executable -m wsbench judge` children run it, as the pod's zzz_wsb_bridge.pth line `import wsb_or_ledger`
does. wsb_or_ledger is a no-op unless WSB_OR_LEDGER is set. Shadows the system's (empty) sitecustomize."""
import wsb_or_ledger  # noqa: F401
