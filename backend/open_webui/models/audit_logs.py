import time
import uuid
from typing import Optional

from pydantic import BaseModel, ConfigDict
from sqlalchemy import Column, String, Text, BigInteger

from open_webui.internal.db import Base, get_db, engine


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    event_type = Column(String, nullable=False)
    user_id = Column(String, nullable=True)
    user_email = Column(String, nullable=True)
    user_name = Column(String, nullable=True)
    details = Column(Text, nullable=True)
    created_at = Column(BigInteger, nullable=False, default=lambda: int(time.time()))

Base.metadata.create_all(bind=engine)    