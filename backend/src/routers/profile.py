from fastapi import APIRouter

router = APIRouter()


@router.get("/auth/profile")
def profile():
    # TODO: Require JWT, return user profile + role
    return {"id": 1, "phone": "+10000000000", "role": "User"}

