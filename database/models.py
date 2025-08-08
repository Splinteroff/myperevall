from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.sql import func  # Добавляем импорт func
from sqlalchemy.orm import relationship
from database import Base


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(100), unique=True, nullable=False)  # Обязательное поле
    fam = Column(String(50), nullable=False)  # Обязательное поле
    name = Column(String(50), nullable=False)  # Обязательное поле
    otc = Column(String(50))
    phone = Column(String(20), nullable=False)  # Обязательное поле


class PerevalAdded(Base):
    __tablename__ = 'pereval_added'

    id = Column(Integer, primary_key=True, index=True)
    beauty_title = Column(String(255), nullable=False)
    title = Column(String(255), nullable=False)
    other_titles = Column(String(255))
    connect = Column(String(255))
    add_time = Column(DateTime(timezone=True), server_default=func.now())  # Исправленный тип
    status = Column(String(10), default='new', nullable=False)  # Добавлено ограничение

    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    coords_id = Column(Integer, ForeignKey('coords.id'), nullable=False)
    level_id = Column(Integer, ForeignKey('levels.id'), nullable=False)

    user = relationship("User")
    coords = relationship("Coords")
    level = relationship("Level")
    images = relationship("Image", back_populates="pereval")


class Image(Base):
    __tablename__ = 'images'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)  # Обязательное поле
    img = Column(String, nullable=False)  # Обязательное поле
    pereval_id = Column(Integer, ForeignKey('pereval_added.id'), nullable=False)

    pereval = relationship("PerevalAdded", back_populates="images")