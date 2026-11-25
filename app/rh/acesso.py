"""Quem gere o RH e quem bate ponto (feature 363, Princípio XIII).

Os dois gates leem o papel REAL (``user.roles``): o "Ver como" do Superadmin não abre nem fecha
nenhuma destas portas. Atestado é dado de saúde, e ninguém bate ponto por outra pessoa (FR-044).
"""

from app import db
from app.constants import RoleName
from app.models import JornadaTrabalho, User
from app.rh import relogio


def pode_gerir_rh(user: User) -> bool:
    """True para o Superadmin real. Ponto único: trocar por um papel de RH é mudar esta linha."""
    return any(r.name.upper() == RoleName.SUPERADMIN for r in getattr(user, "roles", []))


def bate_ponto(user: User) -> bool:
    """True para quem tem acesso ao sistema e jornada valendo hoje (FR-003)."""
    if not (getattr(user, "is_active", False) and getattr(user, "has_access", False)):
        return False
    hoje = relogio.hoje()
    vigente = (
        db.session.query(JornadaTrabalho.id)
        .filter(
            JornadaTrabalho.user_id == user.id,
            JornadaTrabalho.inicio_em <= hoje,
            db.or_(JornadaTrabalho.fim_em.is_(None), JornadaTrabalho.fim_em >= hoje),
        )
        .first()
    )
    return vigente is not None
