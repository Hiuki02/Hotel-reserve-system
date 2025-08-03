from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.database.base import Base


class UserSchema(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String, nullable= False)
    email = Column(String, nullable= False, unique = True)
    password = Column(String, nullable= False)
    
class CategorySchema(Base):
    __tablename__ = 'categories'
    id = Column(Integer, primary_key=True, autoincrement=True)
    type = Column(String, nullable=False)
    description = Column(String, nullable=True)
    Value = Column(String, nullable=False)
    
class RoomSchema(Base):
    __tablename__ = 'rooms'
    id = Column(Integer, primary_key=True, autoincrement=True)
    number = Column(Integer, nullable =False)
    reservation = Column(Boolean, default = False)
    banner = Column(String, nullable=True)
    category_id = Column(Integer, ForeignKey('categories.id'))
    
    category = relationship("CategorySchema", backref="rooms", lazy='subquery')
    
class OrderSchema(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True, autoincrement=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    check_in = Column(String, nullable=False)
    check_out = Column(String, nullable=False)
    finish = Column(Boolean, default=False)
    room_id = Column(Integer, ForeignKey('rooms.id'), unique=True)
    
    room = relationship ("RoomSchema", backref="orders", lazy='subquery')
    
    user_id = Column(Integer, ForeignKey('users.id'))
    
    user = relationship("UserSchema", backref="orders", lazy='subquery')
    



