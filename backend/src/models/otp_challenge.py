from __future__ import annotations

from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from src.db.session import Base


class OtpChallenge(Base):
    __tablename__ = "otp_challenges"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    phone: Mapped[str] = mapped_column(String(32), index=True)

    otp_code: Mapped[str] = mapped_column(String(16))
    expires_at: Mapped[DateTime]

    # Rate limit helper (optional in DB fallback)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())
