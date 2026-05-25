from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Achievements(BaseModel):
    user_id: int
    badge_key: str
    badge_name: str
    badge_description: Optional[str]=None
    badge_icon_url: Optional[str]=None
    progress_current: int
    progress_target: int
    earned_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadAchievements(BaseModel):
    user_id: int
    badge_key: str
    badge_name: str
    badge_description: Optional[str]=None
    badge_icon_url: Optional[str]=None
    progress_current: int
    progress_target: int
    earned_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ChatMessages(BaseModel):
    user_id: int
    session_id: Optional[Union[int, float]]=None
    role: str
    content: str
    referenced_entry_ids: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadChatMessages(BaseModel):
    user_id: int
    session_id: Optional[Union[int, float]]=None
    role: str
    content: str
    referenced_entry_ids: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ChatSessions(BaseModel):
    user_id: int
    session_title: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadChatSessions(BaseModel):
    user_id: int
    session_title: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DreamEntries(BaseModel):
    user_id: int
    title: Optional[str]=None
    content_text: Optional[str]=None
    voice_recording_url: Optional[str]=None
    transcription_text: Optional[str]=None
    category: str
    pre_sleep_mood: Optional[Union[int, float]]=None
    post_wake_mood: Optional[Union[int, float]]=None
    dream_date: Optional[str]=None
    analysis_status: str
    ai_interpretation: Optional[str]=None
    ai_reflection_questions: Optional[str]=None
    ai_themes: Optional[str]=None
    ai_symbols: Optional[str]=None
    ai_emotions: Optional[str]=None
    ai_characters: Optional[str]=None
    ai_artwork_url: Optional[str]=None
    ai_artwork_regeneration_count: int
    dream_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadDreamEntries(BaseModel):
    user_id: int
    title: Optional[str]=None
    content_text: Optional[str]=None
    voice_recording_url: Optional[str]=None
    transcription_text: Optional[str]=None
    category: str
    pre_sleep_mood: Optional[Union[int, float]]=None
    post_wake_mood: Optional[Union[int, float]]=None
    dream_date: Optional[str]=None
    analysis_status: str
    ai_interpretation: Optional[str]=None
    ai_reflection_questions: Optional[str]=None
    ai_themes: Optional[str]=None
    ai_symbols: Optional[str]=None
    ai_emotions: Optional[str]=None
    ai_characters: Optional[str]=None
    ai_artwork_url: Optional[str]=None
    ai_artwork_regeneration_count: int
    dream_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DreamReports(BaseModel):
    user_id: int
    report_type: str
    period_start_dt: Any
    period_end_dt: Any
    ai_narrative_summary: Optional[str]=None
    top_symbols: Optional[str]=None
    top_themes: Optional[str]=None
    emotional_trend_data: Optional[str]=None
    dream_frequency_data: Optional[str]=None
    mood_correlation_data: Optional[str]=None
    pdf_url: Optional[str]=None
    generated_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadDreamReports(BaseModel):
    user_id: int
    report_type: str
    period_start_dt: Any
    period_end_dt: Any
    ai_narrative_summary: Optional[str]=None
    top_symbols: Optional[str]=None
    top_themes: Optional[str]=None
    emotional_trend_data: Optional[str]=None
    dream_frequency_data: Optional[str]=None
    mood_correlation_data: Optional[str]=None
    pdf_url: Optional[str]=None
    generated_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DreamTags(BaseModel):
    dream_entry_id: int
    tag_type: str
    tag_value: str
    occurrence_count: int
    created_at_dt: Optional[Any]=None


class ReadDreamTags(BaseModel):
    dream_entry_id: int
    tag_type: str
    tag_value: str
    occurrence_count: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: int
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    sleep_time_preference: Optional[str]=None
    current_streak: int
    longest_streak: int
    total_dreams_count: int
    onboarding_completed: int
    notification_preferences: Optional[str]=None
    dream_goals: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: int
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    sleep_time_preference: Optional[str]=None
    current_streak: int
    longest_streak: int
    total_dreams_count: int
    onboarding_completed: int
    notification_preferences: Optional[str]=None
    dream_goals: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class StreakHistory(BaseModel):
    user_id: int
    streak_start_dt: Any
    streak_end_dt: Optional[Any]=None
    streak_length: int
    broken_reason: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadStreakHistory(BaseModel):
    user_id: int
    streak_start_dt: Any
    streak_end_dt: Optional[Any]=None
    streak_length: int
    broken_reason: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SymbolPatterns(BaseModel):
    user_id: int
    symbol_value: str
    occurrence_count: int
    first_seen_dt: Optional[Any]=None
    last_seen_dt: Optional[Any]=None
    ai_personal_meaning: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadSymbolPatterns(BaseModel):
    user_id: int
    symbol_value: str
    occurrence_count: int
    first_seen_dt: Optional[Any]=None
    last_seen_dt: Optional[Any]=None
    ai_personal_meaning: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserOnboarding(BaseModel):
    user_id: int
    sleep_frequency: Optional[str]=None
    primary_goal: Optional[str]=None
    experience_level: Optional[str]=None
    preferred_entry_mode: Optional[str]=None
    notification_time: Optional[str]=None
    step_completed: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserOnboarding(BaseModel):
    user_id: int
    sleep_frequency: Optional[str]=None
    primary_goal: Optional[str]=None
    experience_level: Optional[str]=None
    preferred_entry_mode: Optional[str]=None
    notification_time: Optional[str]=None
    step_completed: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostStreakHistory(BaseModel):
    user_id: int = Field(...)
    streak_start_dt: str = Field(..., max_length=100)
    streak_end_dt: Optional[str]=None
    streak_length: int = Field(...)
    broken_reason: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutStreakHistoryId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    streak_start_dt: str = Field(..., max_length=100)
    streak_end_dt: Optional[str]=None
    streak_length: int = Field(...)
    broken_reason: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAchievements(BaseModel):
    user_id: int = Field(...)
    badge_key: str = Field(..., max_length=100)
    badge_name: str = Field(..., max_length=100)
    badge_description: Optional[str]=None
    badge_icon_url: Optional[str]=None
    progress_current: int = Field(...)
    progress_target: int = Field(...)
    earned_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAchievementsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    badge_key: str = Field(..., max_length=100)
    badge_name: str = Field(..., max_length=100)
    badge_description: Optional[str]=None
    badge_icon_url: Optional[str]=None
    progress_current: int = Field(...)
    progress_target: int = Field(...)
    earned_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserOnboarding(BaseModel):
    user_id: Union[int, float] = Field(...)
    sleep_frequency: Optional[str]=None
    primary_goal: Optional[str]=None
    experience_level: Optional[str]=None
    preferred_entry_mode: Optional[str]=None
    notification_time: Optional[str]=None
    step_completed: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserOnboardingId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    sleep_frequency: Optional[str]=None
    primary_goal: Optional[str]=None
    experience_level: Optional[str]=None
    preferred_entry_mode: Optional[str]=None
    notification_time: Optional[str]=None
    step_completed: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSymbolPatterns(BaseModel):
    user_id: Union[int, float] = Field(...)
    symbol_value: str = Field(..., max_length=100)
    occurrence_count: Union[int, float] = Field(...)
    first_seen_dt: Optional[str]=None
    last_seen_dt: Optional[str]=None
    ai_personal_meaning: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSymbolPatternsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    symbol_value: str = Field(..., max_length=100)
    occurrence_count: Union[int, float] = Field(...)
    first_seen_dt: Optional[str]=None
    last_seen_dt: Optional[str]=None
    ai_personal_meaning: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostChatSessions(BaseModel):
    user_id: Union[int, float] = Field(...)
    session_title: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutChatSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    session_title: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    sleep_time_preference: Optional[str]=None
    current_streak: Union[int, float] = Field(...)
    longest_streak: Union[int, float] = Field(...)
    total_dreams_count: Union[int, float] = Field(...)
    onboarding_completed: Union[int, float] = Field(...)
    notification_preferences: Optional[str]=None
    dream_goals: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    sleep_time_preference: Optional[str]=None
    current_streak: Union[int, float] = Field(...)
    longest_streak: Union[int, float] = Field(...)
    total_dreams_count: Union[int, float] = Field(...)
    onboarding_completed: Union[int, float] = Field(...)
    notification_preferences: Optional[str]=None
    dream_goals: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDreamReports(BaseModel):
    user_id: Union[int, float] = Field(...)
    report_type: str = Field(..., max_length=20)
    period_start_dt: str = Field(..., max_length=100)
    period_end_dt: str = Field(..., max_length=100)
    ai_narrative_summary: Optional[str]=None
    top_symbols: Optional[str]=None
    top_themes: Optional[str]=None
    emotional_trend_data: Optional[str]=None
    dream_frequency_data: Optional[str]=None
    mood_correlation_data: Optional[str]=None
    pdf_url: Optional[str]=None
    generated_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDreamReportsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    report_type: str = Field(..., max_length=20)
    period_start_dt: str = Field(..., max_length=100)
    period_end_dt: str = Field(..., max_length=100)
    ai_narrative_summary: Optional[str]=None
    top_symbols: Optional[str]=None
    top_themes: Optional[str]=None
    emotional_trend_data: Optional[str]=None
    dream_frequency_data: Optional[str]=None
    mood_correlation_data: Optional[str]=None
    pdf_url: Optional[str]=None
    generated_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostChatMessages(BaseModel):
    user_id: Union[int, float] = Field(...)
    session_id: Optional[Union[int, float]]=None
    role: str = Field(..., max_length=20)
    content: str = Field(..., max_length=100)
    referenced_entry_ids: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutChatMessagesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    session_id: Optional[Union[int, float]]=None
    role: str = Field(..., max_length=20)
    content: str = Field(..., max_length=100)
    referenced_entry_ids: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDreamTags(BaseModel):
    dream_entry_id: Union[int, float] = Field(...)
    tag_type: str = Field(..., max_length=50)
    tag_value: str = Field(..., max_length=100)
    occurrence_count: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDreamTagsId(BaseModel):
    id: str = Field(..., max_length=100)
    dream_entry_id: Union[int, float] = Field(...)
    tag_type: str = Field(..., max_length=50)
    tag_value: str = Field(..., max_length=100)
    occurrence_count: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDreamEntries(BaseModel):
    user_id: Union[int, float] = Field(...)
    title: Optional[str]=None
    content_text: Optional[str]=None
    voice_recording_url: Optional[str]=None
    transcription_text: Optional[str]=None
    category: str = Field(..., max_length=50)
    pre_sleep_mood: Optional[Union[int, float]]=None
    post_wake_mood: Optional[Union[int, float]]=None
    dream_date: Optional[str]=None
    analysis_status: str = Field(..., max_length=20)
    ai_interpretation: Optional[str]=None
    ai_reflection_questions: Optional[str]=None
    ai_themes: Optional[str]=None
    ai_symbols: Optional[str]=None
    ai_emotions: Optional[str]=None
    ai_characters: Optional[str]=None
    ai_artwork_url: Optional[str]=None
    ai_artwork_regeneration_count: Union[int, float] = Field(...)
    dream_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDreamEntriesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    title: Optional[str]=None
    content_text: Optional[str]=None
    voice_recording_url: Optional[str]=None
    transcription_text: Optional[str]=None
    category: str = Field(..., max_length=50)
    pre_sleep_mood: Optional[Union[int, float]]=None
    post_wake_mood: Optional[Union[int, float]]=None
    dream_date: Optional[str]=None
    analysis_status: str = Field(..., max_length=20)
    ai_interpretation: Optional[str]=None
    ai_reflection_questions: Optional[str]=None
    ai_themes: Optional[str]=None
    ai_symbols: Optional[str]=None
    ai_emotions: Optional[str]=None
    ai_characters: Optional[str]=None
    ai_artwork_url: Optional[str]=None
    ai_artwork_regeneration_count: Union[int, float] = Field(...)
    dream_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetStreakHistoryIdQueryParams(BaseModel):
    """Query parameter validation for get_streak_history_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStreakHistoryIdQueryParams(BaseModel):
    """Query parameter validation for delete_streak_history_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAchievementsIdQueryParams(BaseModel):
    """Query parameter validation for get_achievements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAchievementsIdQueryParams(BaseModel):
    """Query parameter validation for delete_achievements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserOnboardingIdQueryParams(BaseModel):
    """Query parameter validation for get_user_onboarding_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserOnboardingIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_onboarding_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSymbolPatternsIdQueryParams(BaseModel):
    """Query parameter validation for get_symbol_patterns_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSymbolPatternsIdQueryParams(BaseModel):
    """Query parameter validation for delete_symbol_patterns_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetChatSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_chat_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteChatSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_chat_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDreamReportsIdQueryParams(BaseModel):
    """Query parameter validation for get_dream_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDreamReportsIdQueryParams(BaseModel):
    """Query parameter validation for delete_dream_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetChatMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_chat_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteChatMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_chat_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDreamTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_dream_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDreamTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_dream_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDreamEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_dream_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDreamEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_dream_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
