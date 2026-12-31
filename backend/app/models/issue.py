from app.extensions import db


class Issue(db.Model):
    __tablename__ = "issues"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    project_name = db.Column(db.String(120))
    error_message = db.Column(db.Text)
    code_snippet = db.Column(db.Text)
    programming_language = db.Column(db.String(80))
    status = db.Column(db.String(20), default="Open", nullable=False)
    final_solution = db.Column(db.Text)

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

    user = db.relationship(
        "User",
        backref=db.backref("issues", lazy=True)
    )

    troubleshooting_steps = db.relationship(
        "TroubleshootingStep",
        back_populates="issue",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Issue id={self.id} title={self.title}>"

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "title": self.title,
            "description": self.description,
            "project_name": self.project_name,
            "error_message": self.error_message,
            "code_snippet": self.code_snippet,
            "programming_language": self.programming_language,
            "status": self.status,
            "final_solution": self.final_solution,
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
    def from_dict(cls, data, user_id):
        fields = (
            "description",
            "project_name",
            "error_message",
            "code_snippet",
            "programming_language",
            "final_solution"
        )

        values = {
            field: data[field]
            for field in fields
            if field in data
        }

        return cls(
            user_id=user_id,
            title=data["title"].strip(),
            status=data.get("status", "Open"),
            **values
        )

    def update_from_dict(self, data):
        fields = (
            "title",
            "description",
            "project_name",
            "error_message",
            "code_snippet",
            "programming_language",
            "status",
            "final_solution"
        )

        for field in fields:
            if field in data:
                value = data[field]

                if field == "title":
                    value = value.strip()

                setattr(self, field, value)