from sqlalchemy import Column, Integer, String, Text
from ..database import Base


class Problem(Base):
    __tablename__ = "problems"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    code_snippet = Column(Text)
    expected_output = Column(Text)
    function_name = Column(String)


__all__ = ["Problem"]
