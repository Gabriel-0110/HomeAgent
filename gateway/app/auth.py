"""Bearer token authentication for the gateway."""

from fastapi import Depends, HTTPException, Request

from . import config


def verify_token(request: Request) -> None:
    """Validate the Authorization header if a gateway token is configured.

    When HOME_AGENT_GATEWAY_TOKEN is empty the check is skipped, which is
    fine for local dev. In production the token must be set.
    """
    expected = config.GATEWAY_TOKEN
    if not expected:
        return

    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing bearer token.")

    provided = auth[len("Bearer "):].strip()
    if provided != expected:
        raise HTTPException(status_code=403, detail="Invalid bearer token.")
