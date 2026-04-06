from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, ForeignKey, DateTime, Date, Boolean, Text, Enum
from datetime import date, datetime
from typing import List, Optional
from enum import Enum as PyEnum


class CountPLayerChoices(str, PyEnum):
    player6 = 'player6'
    player8 = 'player8'
    player10 = 'player10'
    player12 = 'player12'

class RoleChoices(str, PyEnum):
    Mafia = 'Mafia'
    Detective = 'Detective'
    Doctor = 'Doctor'
    Villager = 'Villager'

class RoomTypeChoices(str, PyEnum):
    all_rooms = 'all_rooms'
    waiting = 'waiting'
    active = 'active'

class LevelRoomChoices(str, PyEnum):
    beginners_room = 'beginners_room'
    only_professionals = 'only_professionals'
    for_friends = 'for_friends'
    tournament = 'tournament'
    quick_game = 'quick_game'


class UserProfile(Base):
    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    avatar: Mapped[Optional[str]] = mapped_column(String)
    first_name: Mapped[str] = mapped_column(String(50))
    last_name: Mapped[str] = mapped_column(String(60))
    username: Mapped[str] = mapped_column(String, unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    vip: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    favorite_role: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    last_login: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    user_player: Mapped[List['Player']] = relationship(back_populates='player_user',
                                                         cascade='all, delete-orphan')
    night_user: Mapped[List['NightAction']] = relationship(back_populates='user_night',
                                                           cascade='all, delete-orphan')
    owner_user: Mapped[List['Room']] = relationship(back_populates='owner',
                                                    cascade='all, delete-orphan')
    achievement_user: Mapped[List['Achievement']] = relationship(back_populates='achievement',
                                                                 cascade='all, delete-orphan')


class HistoryGame(Base):
    __tablename__ = 'history_game'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    game_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    duration: Mapped[int] = mapped_column(Integer)
    players_count: Mapped[int] = mapped_column(Integer)
    role: Mapped[str] = mapped_column(String)
    result: Mapped[str] = mapped_column(String)

class UserStats(Base):
    __tablename__ = 'user_stats'

    total_games: Mapped[int] = mapped_column(default=0)
    wins: Mapped[int] = mapped_column(default=0)
    losses: Mapped[int] = mapped_column(default=0)


class Room(Base):
    __tablename__ = 'room'

    id: Mapped[int] = mapped_column(Integer,primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    owner: Mapped[UserProfile] = relationship(back_populates='owner_user')
    code: Mapped[str] = mapped_column(String(10), unique=True, index=True, nullable=False)
    is_private: Mapped[bool] = mapped_column(Boolean, default=False)
    max_players: Mapped[int] = mapped_column(default=10)
    room_type: Mapped[RoomTypeChoices] = mapped_column(Enum(RoomTypeChoices))
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices)) #random
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    started_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    finished_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True, default=datetime.utcnow)
    room_player: Mapped[List['Player']] = relationship(back_populates='player_room',
                                                       cascade='all, delete-orphan')
    room_night: Mapped[List['NightAction']] = relationship(back_populates='night_room',
                                                           cascade='all, delete-orphan')
    room_levels: Mapped[LevelRoomChoices] = mapped_column(Enum(LevelRoomChoices))


class CreateRoom(Base):
    __tablename__ = 'create_room'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(100))
    max_player: Mapped[CountPLayerChoices] = mapped_column(Enum(CountPLayerChoices), default=CountPLayerChoices.player10)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices)) #random
    room_level: Mapped[LevelRoomChoices] = mapped_column(Enum(LevelRoomChoices))

class Player(Base):
    __tablename__ = 'players'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    player_user: Mapped[UserProfile] = relationship(back_populates='user_player')
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    player_room: Mapped[Room] = relationship(back_populates='room_player')
    role: Mapped[Optional[str]] = mapped_column(String(30), nullable=True)
    joined_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    died_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)


class NightAction(Base):
    __tablename__ = 'night_action'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    action_type: Mapped[str] = mapped_column(String(20), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    night_room: Mapped[Room] = relationship(back_populates='room_night')
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    user_night: Mapped[UserProfile] = relationship(back_populates='night_user')

class DutyPlayers(Base):
    __tablename__ = 'duty'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    duty_doctor: Mapped[str] = mapped_column(Text)
    duty_mafia: Mapped[str] = mapped_column(Text)
    duty_detective: Mapped[str] = mapped_column(Text)
    duty_villager: Mapped[str] = mapped_column(Text)

class Achievement(Base):
    __tablename__ = 'achievement'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String)
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    achievement: Mapped[UserProfile] = relationship(back_populates='achievement_user')
    description: Mapped[str] = mapped_column(Text)
    avatar: Mapped[str] = mapped_column(String)
    received: Mapped[bool] = mapped_column(Boolean, default=False)






