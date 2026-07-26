from flask_sqlalchemy import SQLAlchemy

db=SQLAlchemy()

class Student(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(100), nullable=False)
    roll_number=db.Column(db.String(20), unique=True, nullable=False)               
    department=db.Column(db.String(50), nullable=False)
    email=db.Column(db.String(100), unique=True, nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'roll_number': self.roll_number,
            'department': self.department,
            'email': self.email
        }