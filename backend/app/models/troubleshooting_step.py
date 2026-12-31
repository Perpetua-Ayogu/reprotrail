from app.extensions import db


class TroubleshootingStep(db.Model):
    __tablename__ = "troubleshooting_steps"

    id = db.Column(db.Integer, primary_key=True)

    issue_id = db.Column(
        db.Integer,
        db.ForeignKey("issues.id", ondelete="CASCADE"),
        nullable=False
    )

    step = db.Column(db.Text, nullable=False)
    outcome = db.Column(db.Text)

    created_at = db.Column(
        db.DateTime(timezone=True),
        server_default=db.func.now(),
        nullable=False
    )

    updated_at = db.Column(
        db.DateTime(timezone=True),
        server_default=db.func.now(),
        onupdate=db.func.now(),
        nullable=False
    )

    issue = db.relationship(
        "Issue",
        back_populates="troubleshooting_steps"
    )

    def __repr__(self):
        return f"<TroubleshootingStep id={self.id} issue_id={self.issue_id}>"

    def to_dict(self):
        return {
            "id": self.id,
            "issue_id": self.issue_id,
            "step": self.step,
            "outcome": self.outcome,
            "created_at": (
                self.created_at.isoformat()
                if self.created_at else None
            ),
            "updated_at": (
                self.updated_at.isoformat()
                if self.updated_at else None
            )
        }

    @classmethod
    def from_dict(cls, data, issue_id):
        return cls(
            issue_id=issue_id,
            step=data["step"].strip(),
            outcome=data.get("outcome")
        )

    def update_from_dict(self, data):
        if "step" in data:
            self.step = data["step"].strip()

        if "outcome" in data:
            self.outcome = data["outcome"]