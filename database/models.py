
from datetime import datetime, timezone

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class PasswordAnalysis(db.Model):
    __tablename__ = "password_analysis"

    id = db.Column(db.Integer, primary_key=True)

    score = db.Column(db.Integer, nullable=False)
    strength = db.Column(db.String(30), nullable=False)

    common_password = db.Column(
        db.Boolean,
        nullable=False,
        default=False
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    def __repr__(self):
        return (
            f"<PasswordAnalysis "
            f"id={self.id} strength={self.strength}>"
        )
