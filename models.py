from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Achievements(Base):
    __tablename__ = "achievements"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    badge_key = Column(String)
    badge_name = Column(String)
    badge_description = Column(String, nullable=True)
    badge_icon_url = Column(String, nullable=True)
    progress_current = Column(Integer)
    progress_target = Column(Integer)
    earned_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ChatMessages(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    session_id = Column(Integer, nullable=True)
    role = Column(String)
    content = Column(String)
    referenced_entry_ids = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ChatSessions(Base):
    __tablename__ = "chat_sessions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    session_title = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class DreamEntries(Base):
    __tablename__ = "dream_entries"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    title = Column(String, nullable=True)
    content_text = Column(String, nullable=True)
    voice_recording_url = Column(String, nullable=True)
    transcription_text = Column(String, nullable=True)
    category = Column(String)
    pre_sleep_mood = Column(Integer, nullable=True)
    post_wake_mood = Column(Integer, nullable=True)
    dream_date = Column(String, nullable=True)
    analysis_status = Column(String)
    ai_interpretation = Column(String, nullable=True)
    ai_reflection_questions = Column(String, nullable=True)
    ai_themes = Column(String, nullable=True)
    ai_symbols = Column(String, nullable=True)
    ai_emotions = Column(String, nullable=True)
    ai_characters = Column(String, nullable=True)
    ai_artwork_url = Column(String, nullable=True)
    ai_artwork_regeneration_count = Column(Integer)
    dream_date_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class DreamReports(Base):
    __tablename__ = "dream_reports"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    report_type = Column(String)
    period_start_dt = Column(DateTime, server_default=text_sql("now()"))
    period_end_dt = Column(DateTime, server_default=text_sql("now()"))
    ai_narrative_summary = Column(String, nullable=True)
    top_symbols = Column(String, nullable=True)
    top_themes = Column(String, nullable=True)
    emotional_trend_data = Column(String, nullable=True)
    dream_frequency_data = Column(String, nullable=True)
    mood_correlation_data = Column(String, nullable=True)
    pdf_url = Column(String, nullable=True)
    generated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class DreamTags(Base):
    __tablename__ = "dream_tags"

    id = Column(Integer, primary_key=True, autoincrement=True)
    dream_entry_id = Column(Integer)
    tag_type = Column(String)
    tag_value = Column(String)
    occurrence_count = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Profiles(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    display_name = Column(String, nullable=True)
    avatar_url = Column(String, nullable=True)
    sleep_time_preference = Column(String, nullable=True)
    current_streak = Column(Integer)
    longest_streak = Column(Integer)
    total_dreams_count = Column(Integer)
    onboarding_completed = Column(Integer)
    notification_preferences = Column(String, nullable=True)
    dream_goals = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class StreakHistory(Base):
    __tablename__ = "streak_history"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    streak_start_dt = Column(DateTime, server_default=text_sql("now()"))
    streak_end_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    streak_length = Column(Integer)
    broken_reason = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class SymbolPatterns(Base):
    __tablename__ = "symbol_patterns"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    symbol_value = Column(String)
    occurrence_count = Column(Integer)
    first_seen_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    last_seen_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    ai_personal_meaning = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class UserOnboarding(Base):
    __tablename__ = "user_onboarding"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    sleep_frequency = Column(String, nullable=True)
    primary_goal = Column(String, nullable=True)
    experience_level = Column(String, nullable=True)
    preferred_entry_mode = Column(String, nullable=True)
    notification_time = Column(String, nullable=True)
    step_completed = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


