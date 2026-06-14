from fastapi import APIRouter

router = APIRouter()


@router.post("/send-otp")
def send_otp():
    # TODO: Implement OTP flow with rate limiting + expiration (Redis)
    return {"ok": True}


@router.post("/verify-otp")
def verify_otp():
    # TODO: Verify OTP, issue access+refresh JWT with rotation
    return {"ok": True}


@router.post("/logout")
def logout():
    # TODO: Invalidate refresh token for current device
    return {"ok": True}


@router.post("/logout-all")
def logout_all():
    # TODO: Invalidate refresh tokens for user
    return {"ok": True}


@router.post("/refresh-token")
def refresh_token():
    # TODO: Rotate refresh token
    return {"ok": True}

