from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()

class Genre(Base):
    __tablename__ = 'genres'
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    games = relationship("Game", back_populates="genre")

class Platform(Base):
    __tablename__ = 'platforms'
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    games = relationship("Game", back_populates="platform")

class Game(Base):
    __tablename__ = 'games'
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    status = Column(String, default="Not Started")
    genre_id = Column(Integer, ForeignKey('genres.id'))
    platform_id = Column(Integer, ForeignKey('platforms.id'))

    genre = relationship("Genre", back_populates="games")
    platform = relationship("Platform", back_populates="games")
