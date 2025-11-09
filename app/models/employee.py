from sqlalchemy import (
    Column,
    Integer,
    String,
    Enum,
    Boolean,
    TIMESTAMP,
    Text,
    func,
)
from app.database.connection import Base
import enum

class RoleEnum(str, enum.Enum):
    admin = "admin"
    employee = "employee"
    manager = "manager"

class Employee(Base):
    __tablename__ = "employee"

    employee_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    full_name = Column(String(255), nullable=False, index=True)
    phone = Column(String(20), nullable=False, unique=True)
    email = Column(String(255), nullable=True, unique=True)
    password = Column(String(255), nullable=False)
    role = Column(Enum(RoleEnum), nullable=False, default=RoleEnum.employee)

    address = Column(String(255), nullable=True)
    city = Column(String(100), nullable=True)
    district = Column(String(100), nullable=True)

    profile_url = Column(String(255), nullable=True)
    bio = Column(Text, nullable=True)
    date_of_birth = Column(TIMESTAMP(timezone=True), nullable=True)
    gender = Column(Enum("male", "female", "other", name="gender_enum"), nullable=True)
    is_verified = Column(Boolean, default=False)
    last_login = Column(TIMESTAMP(timezone=True), nullable=True)
    joined_at = Column(TIMESTAMP(timezone=True), server_default=func.current_timestamp())
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.current_timestamp())
    updated_at = Column(
        TIMESTAMP(timezone=True),
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
    )

    @property
    def full_address(self):
        parts = [self.address, self.city, self.district]
        return ", ".join(filter(None, parts))
