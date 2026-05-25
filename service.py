from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_profiles(
    request: Request,
    db: Session,
):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_streak_history(
    request: Request,
    db: Session,
):

    query = db.query(models.StreakHistory)

    streak_history_all = query.all()
    streak_history_all = (
        [new_data.to_dict() for new_data in streak_history_all]
        if streak_history_all
        else streak_history_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"streak_history_all": streak_history_all},
    }
    return res


async def get_symbol_patterns(
    request: Request,
    db: Session,
):

    query = db.query(models.SymbolPatterns)

    symbol_patterns_all = query.all()
    symbol_patterns_all = (
        [new_data.to_dict() for new_data in symbol_patterns_all]
        if symbol_patterns_all
        else symbol_patterns_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"symbol_patterns_all": symbol_patterns_all},
    }
    return res


async def get_chat_sessions(
    request: Request,
    db: Session,
):

    query = db.query(models.ChatSessions)

    chat_sessions_all = query.all()
    chat_sessions_all = (
        [new_data.to_dict() for new_data in chat_sessions_all]
        if chat_sessions_all
        else chat_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_sessions_all": chat_sessions_all},
    }
    return res


async def get_chat_messages(
    request: Request,
    db: Session,
):

    query = db.query(models.ChatMessages)

    chat_messages_all = query.all()
    chat_messages_all = (
        [new_data.to_dict() for new_data in chat_messages_all]
        if chat_messages_all
        else chat_messages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_messages_all": chat_messages_all},
    }
    return res


async def get_dream_reports(
    request: Request,
    db: Session,
):

    query = db.query(models.DreamReports)

    dream_reports_all = query.all()
    dream_reports_all = (
        [new_data.to_dict() for new_data in dream_reports_all]
        if dream_reports_all
        else dream_reports_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dream_reports_all": dream_reports_all},
    }
    return res


async def get_dream_tags(
    request: Request,
    db: Session,
):

    query = db.query(models.DreamTags)

    dream_tags_all = query.all()
    dream_tags_all = (
        [new_data.to_dict() for new_data in dream_tags_all]
        if dream_tags_all
        else dream_tags_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dream_tags_all": dream_tags_all},
    }
    return res


async def get_user_onboarding(
    request: Request,
    db: Session,
):

    query = db.query(models.UserOnboarding)

    user_onboarding_all = query.all()
    user_onboarding_all = (
        [new_data.to_dict() for new_data in user_onboarding_all]
        if user_onboarding_all
        else user_onboarding_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_onboarding_all": user_onboarding_all},
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """zfeIGyPVxSaiQFes06ca4PNPRMJWtPwH_D8qAMSh6h0="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_achievements(
    request: Request,
    db: Session,
):

    query = db.query(models.Achievements)

    achievements_all = query.all()
    achievements_all = (
        [new_data.to_dict() for new_data in achievements_all]
        if achievements_all
        else achievements_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"achievements_all": achievements_all},
    }
    return res


async def get_dream_entries(
    request: Request,
    db: Session,
):

    query = db.query(models.DreamEntries)

    dream_entries_all = query.all()
    dream_entries_all = (
        [new_data.to_dict() for new_data in dream_entries_all]
        if dream_entries_all
        else dream_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dream_entries_all": dream_entries_all},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request,
    db: Session,
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """zfeIGyPVxSaiQFes06ca4PNPRMJWtPwH_D8qAMSh6h0="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_streak_history_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.StreakHistory)
    query = query.filter(and_(models.StreakHistory.id == id))

    streak_history_one = query.first()

    streak_history_one = (
        (
            streak_history_one.to_dict()
            if hasattr(streak_history_one, "to_dict")
            else vars(streak_history_one)
        )
        if streak_history_one
        else streak_history_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"streak_history_one": streak_history_one},
    }
    return res


async def post_streak_history(
    request: Request,
    db: Session,
    raw_data: schemas.PostStreakHistory,
):
    user_id: Union[int, float] = raw_data.user_id
    streak_start_dt: str = convert_to_datetime(raw_data.streak_start_dt)
    streak_end_dt: str = convert_to_datetime(raw_data.streak_end_dt)
    streak_length: Union[int, float] = raw_data.streak_length
    broken_reason: str = raw_data.broken_reason
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "broken_reason": broken_reason,
        "created_at_dt": created_at_dt,
        "streak_end_dt": streak_end_dt,
        "streak_length": streak_length,
        "streak_start_dt": streak_start_dt,
    }
    new_streak_history = models.StreakHistory(**record_to_be_added)
    db.add(new_streak_history)
    db.commit()
    db.refresh(new_streak_history)
    streak_history_inserted_record = new_streak_history.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"streak_history_inserted_record": streak_history_inserted_record},
    }
    return res


async def put_streak_history_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutStreakHistoryId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    streak_start_dt: str = convert_to_datetime(raw_data.streak_start_dt)
    streak_end_dt: str = convert_to_datetime(raw_data.streak_end_dt)
    streak_length: Union[int, float] = raw_data.streak_length
    broken_reason: str = raw_data.broken_reason
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.StreakHistory)
    query = query.filter(and_(models.StreakHistory.id == id))
    streak_history_edited_record = query.first()

    if streak_history_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "broken_reason": broken_reason,
            "created_at_dt": created_at_dt,
            "streak_end_dt": streak_end_dt,
            "streak_length": streak_length,
            "streak_start_dt": streak_start_dt,
        }.items():
            setattr(streak_history_edited_record, key, value)

        db.commit()

        db.refresh(streak_history_edited_record)

        streak_history_edited_record = (
            streak_history_edited_record.to_dict()
            if hasattr(streak_history_edited_record, "to_dict")
            else vars(streak_history_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"streak_history_edited_record": streak_history_edited_record},
    }
    return res


async def delete_streak_history_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.StreakHistory)
    query = query.filter(and_(models.StreakHistory.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        streak_history_deleted = record_to_delete.to_dict()
    else:
        streak_history_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"streak_history_deleted": streak_history_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request,
    db: Session,
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJhcHVydmEuc21yaXRpQG1heXNvbi5kZXYiLCAidXNlcl9pZCI6ICJiNWNiNmVmMDI2MDY0ZmRiODE5NzNiNzIxYzFjYzQyZCIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTEyIiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICJBcHVydmFTbXJpdGkiLCAic2lnbnVwX3F1ZXN0aW9uIjogMCwgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3ODAyOTQ3ODgsICJleHBpcnlfdGltZSI6IDE3ODAyOTQ3ODh9lQ-ryfm6kOc8jqRjS_kO0ceWvCHUrb-Mc5WYKuWWltIY8kvpa3qrokzgsaB95WyxmcJSX0KtT9nBnZMvIERYAw",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_8e15e822181d4e9f94137c866dc8d47c",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_achievements_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Achievements)
    query = query.filter(and_(models.Achievements.id == id))

    achievements_one = query.first()

    achievements_one = (
        (
            achievements_one.to_dict()
            if hasattr(achievements_one, "to_dict")
            else vars(achievements_one)
        )
        if achievements_one
        else achievements_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"achievements_one": achievements_one},
    }
    return res


async def post_achievements(
    request: Request,
    db: Session,
    raw_data: schemas.PostAchievements,
):
    user_id: Union[int, float] = raw_data.user_id
    badge_key: str = raw_data.badge_key
    badge_name: str = raw_data.badge_name
    badge_description: str = raw_data.badge_description
    badge_icon_url: str = raw_data.badge_icon_url
    progress_current: Union[int, float] = raw_data.progress_current
    progress_target: Union[int, float] = raw_data.progress_target
    earned_at_dt: str = convert_to_datetime(raw_data.earned_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "badge_key": badge_key,
        "badge_name": badge_name,
        "earned_at_dt": earned_at_dt,
        "created_at_dt": created_at_dt,
        "badge_icon_url": badge_icon_url,
        "progress_target": progress_target,
        "progress_current": progress_current,
        "badge_description": badge_description,
    }
    new_achievements = models.Achievements(**record_to_be_added)
    db.add(new_achievements)
    db.commit()
    db.refresh(new_achievements)
    achievements_inserted_record = new_achievements.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"achievements_inserted_record": achievements_inserted_record},
    }
    return res


async def put_achievements_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAchievementsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    badge_key: str = raw_data.badge_key
    badge_name: str = raw_data.badge_name
    badge_description: str = raw_data.badge_description
    badge_icon_url: str = raw_data.badge_icon_url
    progress_current: Union[int, float] = raw_data.progress_current
    progress_target: Union[int, float] = raw_data.progress_target
    earned_at_dt: str = convert_to_datetime(raw_data.earned_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Achievements)
    query = query.filter(and_(models.Achievements.id == id))
    achievements_edited_record = query.first()

    if achievements_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "badge_key": badge_key,
            "badge_name": badge_name,
            "earned_at_dt": earned_at_dt,
            "created_at_dt": created_at_dt,
            "badge_icon_url": badge_icon_url,
            "progress_target": progress_target,
            "progress_current": progress_current,
            "badge_description": badge_description,
        }.items():
            setattr(achievements_edited_record, key, value)

        db.commit()

        db.refresh(achievements_edited_record)

        achievements_edited_record = (
            achievements_edited_record.to_dict()
            if hasattr(achievements_edited_record, "to_dict")
            else vars(achievements_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"achievements_edited_record": achievements_edited_record},
    }
    return res


async def delete_achievements_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Achievements)
    query = query.filter(and_(models.Achievements.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        achievements_deleted = record_to_delete.to_dict()
    else:
        achievements_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"achievements_deleted": achievements_deleted},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_user_onboarding_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserOnboarding)
    query = query.filter(and_(models.UserOnboarding.id == id))

    user_onboarding_one = query.first()

    user_onboarding_one = (
        (
            user_onboarding_one.to_dict()
            if hasattr(user_onboarding_one, "to_dict")
            else vars(user_onboarding_one)
        )
        if user_onboarding_one
        else user_onboarding_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_onboarding_one": user_onboarding_one},
    }
    return res


async def post_user_onboarding(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserOnboarding,
):
    user_id: Union[int, float] = raw_data.user_id
    sleep_frequency: str = raw_data.sleep_frequency
    primary_goal: str = raw_data.primary_goal
    experience_level: str = raw_data.experience_level
    preferred_entry_mode: str = raw_data.preferred_entry_mode
    notification_time: str = convert_to_datetime(raw_data.notification_time)
    step_completed: Union[int, float] = raw_data.step_completed
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "primary_goal": primary_goal,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "step_completed": step_completed,
        "sleep_frequency": sleep_frequency,
        "experience_level": experience_level,
        "notification_time": notification_time,
        "preferred_entry_mode": preferred_entry_mode,
    }
    new_user_onboarding = models.UserOnboarding(**record_to_be_added)
    db.add(new_user_onboarding)
    db.commit()
    db.refresh(new_user_onboarding)
    user_onboarding_inserted_record = new_user_onboarding.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_onboarding_inserted_record": user_onboarding_inserted_record},
    }
    return res


async def put_user_onboarding_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserOnboardingId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    sleep_frequency: str = raw_data.sleep_frequency
    primary_goal: str = raw_data.primary_goal
    experience_level: str = raw_data.experience_level
    preferred_entry_mode: str = raw_data.preferred_entry_mode
    notification_time: str = convert_to_datetime(raw_data.notification_time)
    step_completed: Union[int, float] = raw_data.step_completed
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.UserOnboarding)
    query = query.filter(and_(models.UserOnboarding.id == id))
    user_onboarding_edited_record = query.first()

    if user_onboarding_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "primary_goal": primary_goal,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "step_completed": step_completed,
            "sleep_frequency": sleep_frequency,
            "experience_level": experience_level,
            "notification_time": notification_time,
            "preferred_entry_mode": preferred_entry_mode,
        }.items():
            setattr(user_onboarding_edited_record, key, value)

        db.commit()

        db.refresh(user_onboarding_edited_record)

        user_onboarding_edited_record = (
            user_onboarding_edited_record.to_dict()
            if hasattr(user_onboarding_edited_record, "to_dict")
            else vars(user_onboarding_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_onboarding_edited_record": user_onboarding_edited_record},
    }
    return res


async def delete_user_onboarding_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserOnboarding)
    query = query.filter(and_(models.UserOnboarding.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_onboarding_deleted = record_to_delete.to_dict()
    else:
        user_onboarding_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_onboarding_deleted": user_onboarding_deleted},
    }
    return res


async def get_symbol_patterns_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SymbolPatterns)
    query = query.filter(and_(models.SymbolPatterns.id == id))

    symbol_patterns_one = query.first()

    symbol_patterns_one = (
        (
            symbol_patterns_one.to_dict()
            if hasattr(symbol_patterns_one, "to_dict")
            else vars(symbol_patterns_one)
        )
        if symbol_patterns_one
        else symbol_patterns_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"symbol_patterns_one": symbol_patterns_one},
    }
    return res


async def post_symbol_patterns(
    request: Request,
    db: Session,
    raw_data: schemas.PostSymbolPatterns,
):
    user_id: Union[int, float] = raw_data.user_id
    symbol_value: str = raw_data.symbol_value
    occurrence_count: Union[int, float] = raw_data.occurrence_count
    first_seen_dt: str = convert_to_datetime(raw_data.first_seen_dt)
    last_seen_dt: str = convert_to_datetime(raw_data.last_seen_dt)
    ai_personal_meaning: str = raw_data.ai_personal_meaning
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "last_seen_dt": last_seen_dt,
        "symbol_value": symbol_value,
        "created_at_dt": created_at_dt,
        "first_seen_dt": first_seen_dt,
        "updated_at_dt": updated_at_dt,
        "occurrence_count": occurrence_count,
        "ai_personal_meaning": ai_personal_meaning,
    }
    new_symbol_patterns = models.SymbolPatterns(**record_to_be_added)
    db.add(new_symbol_patterns)
    db.commit()
    db.refresh(new_symbol_patterns)
    symbol_patterns_inserted_record = new_symbol_patterns.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"symbol_patterns_inserted_record": symbol_patterns_inserted_record},
    }
    return res


async def put_symbol_patterns_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSymbolPatternsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    symbol_value: str = raw_data.symbol_value
    occurrence_count: Union[int, float] = raw_data.occurrence_count
    first_seen_dt: str = convert_to_datetime(raw_data.first_seen_dt)
    last_seen_dt: str = convert_to_datetime(raw_data.last_seen_dt)
    ai_personal_meaning: str = raw_data.ai_personal_meaning
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.SymbolPatterns)
    query = query.filter(and_(models.SymbolPatterns.id == id))
    symbol_patterns_edited_record = query.first()

    if symbol_patterns_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "last_seen_dt": last_seen_dt,
            "symbol_value": symbol_value,
            "created_at_dt": created_at_dt,
            "first_seen_dt": first_seen_dt,
            "updated_at_dt": updated_at_dt,
            "occurrence_count": occurrence_count,
            "ai_personal_meaning": ai_personal_meaning,
        }.items():
            setattr(symbol_patterns_edited_record, key, value)

        db.commit()

        db.refresh(symbol_patterns_edited_record)

        symbol_patterns_edited_record = (
            symbol_patterns_edited_record.to_dict()
            if hasattr(symbol_patterns_edited_record, "to_dict")
            else vars(symbol_patterns_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"symbol_patterns_edited_record": symbol_patterns_edited_record},
    }
    return res


async def delete_symbol_patterns_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SymbolPatterns)
    query = query.filter(and_(models.SymbolPatterns.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        symbol_patterns_deleted = record_to_delete.to_dict()
    else:
        symbol_patterns_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"symbol_patterns_deleted": symbol_patterns_deleted},
    }
    return res


async def get_chat_sessions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ChatSessions)
    query = query.filter(and_(models.ChatSessions.id == id))

    chat_sessions_one = query.first()

    chat_sessions_one = (
        (
            chat_sessions_one.to_dict()
            if hasattr(chat_sessions_one, "to_dict")
            else vars(chat_sessions_one)
        )
        if chat_sessions_one
        else chat_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_sessions_one": chat_sessions_one},
    }
    return res


async def post_chat_sessions(
    request: Request,
    db: Session,
    raw_data: schemas.PostChatSessions,
):
    user_id: Union[int, float] = raw_data.user_id
    session_title: str = raw_data.session_title
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "session_title": session_title,
        "updated_at_dt": updated_at_dt,
    }
    new_chat_sessions = models.ChatSessions(**record_to_be_added)
    db.add(new_chat_sessions)
    db.commit()
    db.refresh(new_chat_sessions)
    chat_sessions_inserted_record = new_chat_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_sessions_inserted_record": chat_sessions_inserted_record},
    }
    return res


async def put_chat_sessions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutChatSessionsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    session_title: str = raw_data.session_title
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.ChatSessions)
    query = query.filter(and_(models.ChatSessions.id == id))
    chat_sessions_edited_record = query.first()

    if chat_sessions_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "session_title": session_title,
            "updated_at_dt": updated_at_dt,
        }.items():
            setattr(chat_sessions_edited_record, key, value)

        db.commit()

        db.refresh(chat_sessions_edited_record)

        chat_sessions_edited_record = (
            chat_sessions_edited_record.to_dict()
            if hasattr(chat_sessions_edited_record, "to_dict")
            else vars(chat_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_sessions_edited_record": chat_sessions_edited_record},
    }
    return res


async def delete_chat_sessions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ChatSessions)
    query = query.filter(and_(models.ChatSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        chat_sessions_deleted = record_to_delete.to_dict()
    else:
        chat_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_sessions_deleted": chat_sessions_deleted},
    }
    return res


async def get_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    display_name: str = raw_data.display_name
    avatar_url: str = raw_data.avatar_url
    sleep_time_preference: str = convert_to_datetime(raw_data.sleep_time_preference)
    current_streak: Union[int, float] = raw_data.current_streak
    longest_streak: Union[int, float] = raw_data.longest_streak
    total_dreams_count: Union[int, float] = raw_data.total_dreams_count
    onboarding_completed: Union[int, float] = raw_data.onboarding_completed
    notification_preferences: str = raw_data.notification_preferences
    dream_goals: str = raw_data.dream_goals
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "avatar_url": avatar_url,
        "dream_goals": dream_goals,
        "display_name": display_name,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "total_dreams_count": total_dreams_count,
        "onboarding_completed": onboarding_completed,
        "sleep_time_preference": sleep_time_preference,
        "notification_preferences": notification_preferences,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    display_name: str = raw_data.display_name
    avatar_url: str = raw_data.avatar_url
    sleep_time_preference: str = convert_to_datetime(raw_data.sleep_time_preference)
    current_streak: Union[int, float] = raw_data.current_streak
    longest_streak: Union[int, float] = raw_data.longest_streak
    total_dreams_count: Union[int, float] = raw_data.total_dreams_count
    onboarding_completed: Union[int, float] = raw_data.onboarding_completed
    notification_preferences: str = raw_data.notification_preferences
    dream_goals: str = raw_data.dream_goals
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "avatar_url": avatar_url,
            "dream_goals": dream_goals,
            "display_name": display_name,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "current_streak": current_streak,
            "longest_streak": longest_streak,
            "total_dreams_count": total_dreams_count,
            "onboarding_completed": onboarding_completed,
            "sleep_time_preference": sleep_time_preference,
            "notification_preferences": notification_preferences,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def get_dream_reports_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DreamReports)
    query = query.filter(and_(models.DreamReports.id == id))

    dream_reports_one = query.first()

    dream_reports_one = (
        (
            dream_reports_one.to_dict()
            if hasattr(dream_reports_one, "to_dict")
            else vars(dream_reports_one)
        )
        if dream_reports_one
        else dream_reports_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dream_reports_one": dream_reports_one},
    }
    return res


async def post_dream_reports(
    request: Request,
    db: Session,
    raw_data: schemas.PostDreamReports,
):
    user_id: Union[int, float] = raw_data.user_id
    report_type: str = raw_data.report_type
    period_start_dt: str = convert_to_datetime(raw_data.period_start_dt)
    period_end_dt: str = convert_to_datetime(raw_data.period_end_dt)
    ai_narrative_summary: str = raw_data.ai_narrative_summary
    top_symbols: str = raw_data.top_symbols
    top_themes: str = raw_data.top_themes
    emotional_trend_data: str = raw_data.emotional_trend_data
    dream_frequency_data: str = raw_data.dream_frequency_data
    mood_correlation_data: str = raw_data.mood_correlation_data
    pdf_url: str = raw_data.pdf_url
    generated_at_dt: str = convert_to_datetime(raw_data.generated_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "pdf_url": pdf_url,
        "user_id": user_id,
        "top_themes": top_themes,
        "report_type": report_type,
        "top_symbols": top_symbols,
        "created_at_dt": created_at_dt,
        "period_end_dt": period_end_dt,
        "generated_at_dt": generated_at_dt,
        "period_start_dt": period_start_dt,
        "ai_narrative_summary": ai_narrative_summary,
        "dream_frequency_data": dream_frequency_data,
        "emotional_trend_data": emotional_trend_data,
        "mood_correlation_data": mood_correlation_data,
    }
    new_dream_reports = models.DreamReports(**record_to_be_added)
    db.add(new_dream_reports)
    db.commit()
    db.refresh(new_dream_reports)
    dream_reports_inserted_record = new_dream_reports.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dream_reports_inserted_record": dream_reports_inserted_record},
    }
    return res


async def put_dream_reports_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDreamReportsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    report_type: str = raw_data.report_type
    period_start_dt: str = convert_to_datetime(raw_data.period_start_dt)
    period_end_dt: str = convert_to_datetime(raw_data.period_end_dt)
    ai_narrative_summary: str = raw_data.ai_narrative_summary
    top_symbols: str = raw_data.top_symbols
    top_themes: str = raw_data.top_themes
    emotional_trend_data: str = raw_data.emotional_trend_data
    dream_frequency_data: str = raw_data.dream_frequency_data
    mood_correlation_data: str = raw_data.mood_correlation_data
    pdf_url: str = raw_data.pdf_url
    generated_at_dt: str = convert_to_datetime(raw_data.generated_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.DreamReports)
    query = query.filter(and_(models.DreamReports.id == id))
    dream_reports_edited_record = query.first()

    if dream_reports_edited_record:
        for key, value in {
            "id": id,
            "pdf_url": pdf_url,
            "user_id": user_id,
            "top_themes": top_themes,
            "report_type": report_type,
            "top_symbols": top_symbols,
            "created_at_dt": created_at_dt,
            "period_end_dt": period_end_dt,
            "generated_at_dt": generated_at_dt,
            "period_start_dt": period_start_dt,
            "ai_narrative_summary": ai_narrative_summary,
            "dream_frequency_data": dream_frequency_data,
            "emotional_trend_data": emotional_trend_data,
            "mood_correlation_data": mood_correlation_data,
        }.items():
            setattr(dream_reports_edited_record, key, value)

        db.commit()

        db.refresh(dream_reports_edited_record)

        dream_reports_edited_record = (
            dream_reports_edited_record.to_dict()
            if hasattr(dream_reports_edited_record, "to_dict")
            else vars(dream_reports_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dream_reports_edited_record": dream_reports_edited_record},
    }
    return res


async def delete_dream_reports_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DreamReports)
    query = query.filter(and_(models.DreamReports.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        dream_reports_deleted = record_to_delete.to_dict()
    else:
        dream_reports_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dream_reports_deleted": dream_reports_deleted},
    }
    return res


async def get_chat_messages_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ChatMessages)
    query = query.filter(and_(models.ChatMessages.id == id))

    chat_messages_one = query.first()

    chat_messages_one = (
        (
            chat_messages_one.to_dict()
            if hasattr(chat_messages_one, "to_dict")
            else vars(chat_messages_one)
        )
        if chat_messages_one
        else chat_messages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_messages_one": chat_messages_one},
    }
    return res


async def post_chat_messages(
    request: Request,
    db: Session,
    raw_data: schemas.PostChatMessages,
):
    user_id: Union[int, float] = raw_data.user_id
    session_id: Union[int, float] = raw_data.session_id
    role: str = raw_data.role
    content: str = raw_data.content
    referenced_entry_ids: str = raw_data.referenced_entry_ids
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "content": content,
        "user_id": user_id,
        "session_id": session_id,
        "created_at_dt": created_at_dt,
        "referenced_entry_ids": referenced_entry_ids,
    }
    new_chat_messages = models.ChatMessages(**record_to_be_added)
    db.add(new_chat_messages)
    db.commit()
    db.refresh(new_chat_messages)
    chat_messages_inserted_record = new_chat_messages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_messages_inserted_record": chat_messages_inserted_record},
    }
    return res


async def put_chat_messages_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutChatMessagesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    session_id: Union[int, float] = raw_data.session_id
    role: str = raw_data.role
    content: str = raw_data.content
    referenced_entry_ids: str = raw_data.referenced_entry_ids
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ChatMessages)
    query = query.filter(and_(models.ChatMessages.id == id))
    chat_messages_edited_record = query.first()

    if chat_messages_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "content": content,
            "user_id": user_id,
            "session_id": session_id,
            "created_at_dt": created_at_dt,
            "referenced_entry_ids": referenced_entry_ids,
        }.items():
            setattr(chat_messages_edited_record, key, value)

        db.commit()

        db.refresh(chat_messages_edited_record)

        chat_messages_edited_record = (
            chat_messages_edited_record.to_dict()
            if hasattr(chat_messages_edited_record, "to_dict")
            else vars(chat_messages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_messages_edited_record": chat_messages_edited_record},
    }
    return res


async def delete_chat_messages_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ChatMessages)
    query = query.filter(and_(models.ChatMessages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        chat_messages_deleted = record_to_delete.to_dict()
    else:
        chat_messages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_messages_deleted": chat_messages_deleted},
    }
    return res


async def get_dream_tags_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DreamTags)
    query = query.filter(and_(models.DreamTags.id == id))

    dream_tags_one = query.first()

    dream_tags_one = (
        (
            dream_tags_one.to_dict()
            if hasattr(dream_tags_one, "to_dict")
            else vars(dream_tags_one)
        )
        if dream_tags_one
        else dream_tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dream_tags_one": dream_tags_one},
    }
    return res


async def post_dream_tags(
    request: Request,
    db: Session,
    raw_data: schemas.PostDreamTags,
):
    dream_entry_id: Union[int, float] = raw_data.dream_entry_id
    tag_type: str = raw_data.tag_type
    tag_value: str = raw_data.tag_value
    occurrence_count: Union[int, float] = raw_data.occurrence_count
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "tag_type": tag_type,
        "tag_value": tag_value,
        "created_at_dt": created_at_dt,
        "dream_entry_id": dream_entry_id,
        "occurrence_count": occurrence_count,
    }
    new_dream_tags = models.DreamTags(**record_to_be_added)
    db.add(new_dream_tags)
    db.commit()
    db.refresh(new_dream_tags)
    dream_tags_inserted_record = new_dream_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dream_tags_inserted_record": dream_tags_inserted_record},
    }
    return res


async def put_dream_tags_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDreamTagsId,
):
    id: str = raw_data.id
    dream_entry_id: Union[int, float] = raw_data.dream_entry_id
    tag_type: str = raw_data.tag_type
    tag_value: str = raw_data.tag_value
    occurrence_count: Union[int, float] = raw_data.occurrence_count
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.DreamTags)
    query = query.filter(and_(models.DreamTags.id == id))
    dream_tags_edited_record = query.first()

    if dream_tags_edited_record:
        for key, value in {
            "id": id,
            "tag_type": tag_type,
            "tag_value": tag_value,
            "created_at_dt": created_at_dt,
            "dream_entry_id": dream_entry_id,
            "occurrence_count": occurrence_count,
        }.items():
            setattr(dream_tags_edited_record, key, value)

        db.commit()

        db.refresh(dream_tags_edited_record)

        dream_tags_edited_record = (
            dream_tags_edited_record.to_dict()
            if hasattr(dream_tags_edited_record, "to_dict")
            else vars(dream_tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dream_tags_edited_record": dream_tags_edited_record},
    }
    return res


async def delete_dream_tags_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DreamTags)
    query = query.filter(and_(models.DreamTags.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        dream_tags_deleted = record_to_delete.to_dict()
    else:
        dream_tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dream_tags_deleted": dream_tags_deleted},
    }
    return res


async def get_dream_entries_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DreamEntries)
    query = query.filter(and_(models.DreamEntries.id == id))

    dream_entries_one = query.first()

    dream_entries_one = (
        (
            dream_entries_one.to_dict()
            if hasattr(dream_entries_one, "to_dict")
            else vars(dream_entries_one)
        )
        if dream_entries_one
        else dream_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dream_entries_one": dream_entries_one},
    }
    return res


async def post_dream_entries(
    request: Request,
    db: Session,
    raw_data: schemas.PostDreamEntries,
):
    user_id: Union[int, float] = raw_data.user_id
    title: str = raw_data.title
    content_text: str = raw_data.content_text
    voice_recording_url: str = raw_data.voice_recording_url
    transcription_text: str = raw_data.transcription_text
    category: str = raw_data.category
    pre_sleep_mood: Union[int, float] = raw_data.pre_sleep_mood
    post_wake_mood: Union[int, float] = raw_data.post_wake_mood
    dream_date: str = convert_to_datetime(raw_data.dream_date)
    analysis_status: str = raw_data.analysis_status
    ai_interpretation: str = raw_data.ai_interpretation
    ai_reflection_questions: str = raw_data.ai_reflection_questions
    ai_themes: str = raw_data.ai_themes
    ai_symbols: str = raw_data.ai_symbols
    ai_emotions: str = raw_data.ai_emotions
    ai_characters: str = raw_data.ai_characters
    ai_artwork_url: str = raw_data.ai_artwork_url
    ai_artwork_regeneration_count: Union[int, float] = (
        raw_data.ai_artwork_regeneration_count
    )
    dream_date_dt: str = convert_to_datetime(raw_data.dream_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "category": category,
        "ai_themes": ai_themes,
        "ai_symbols": ai_symbols,
        "dream_date": dream_date,
        "ai_emotions": ai_emotions,
        "content_text": content_text,
        "ai_characters": ai_characters,
        "created_at_dt": created_at_dt,
        "dream_date_dt": dream_date_dt,
        "updated_at_dt": updated_at_dt,
        "ai_artwork_url": ai_artwork_url,
        "post_wake_mood": post_wake_mood,
        "pre_sleep_mood": pre_sleep_mood,
        "analysis_status": analysis_status,
        "ai_interpretation": ai_interpretation,
        "transcription_text": transcription_text,
        "voice_recording_url": voice_recording_url,
        "ai_reflection_questions": ai_reflection_questions,
        "ai_artwork_regeneration_count": ai_artwork_regeneration_count,
    }
    new_dream_entries = models.DreamEntries(**record_to_be_added)
    db.add(new_dream_entries)
    db.commit()
    db.refresh(new_dream_entries)
    dream_entries_inserted_record = new_dream_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dream_entries_inserted_record": dream_entries_inserted_record},
    }
    return res


async def put_dream_entries_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDreamEntriesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    title: str = raw_data.title
    content_text: str = raw_data.content_text
    voice_recording_url: str = raw_data.voice_recording_url
    transcription_text: str = raw_data.transcription_text
    category: str = raw_data.category
    pre_sleep_mood: Union[int, float] = raw_data.pre_sleep_mood
    post_wake_mood: Union[int, float] = raw_data.post_wake_mood
    dream_date: str = convert_to_datetime(raw_data.dream_date)
    analysis_status: str = raw_data.analysis_status
    ai_interpretation: str = raw_data.ai_interpretation
    ai_reflection_questions: str = raw_data.ai_reflection_questions
    ai_themes: str = raw_data.ai_themes
    ai_symbols: str = raw_data.ai_symbols
    ai_emotions: str = raw_data.ai_emotions
    ai_characters: str = raw_data.ai_characters
    ai_artwork_url: str = raw_data.ai_artwork_url
    ai_artwork_regeneration_count: Union[int, float] = (
        raw_data.ai_artwork_regeneration_count
    )
    dream_date_dt: str = convert_to_datetime(raw_data.dream_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.DreamEntries)
    query = query.filter(and_(models.DreamEntries.id == id))
    dream_entries_edited_record = query.first()

    if dream_entries_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "category": category,
            "ai_themes": ai_themes,
            "ai_symbols": ai_symbols,
            "dream_date": dream_date,
            "ai_emotions": ai_emotions,
            "content_text": content_text,
            "ai_characters": ai_characters,
            "created_at_dt": created_at_dt,
            "dream_date_dt": dream_date_dt,
            "updated_at_dt": updated_at_dt,
            "ai_artwork_url": ai_artwork_url,
            "post_wake_mood": post_wake_mood,
            "pre_sleep_mood": pre_sleep_mood,
            "analysis_status": analysis_status,
            "ai_interpretation": ai_interpretation,
            "transcription_text": transcription_text,
            "voice_recording_url": voice_recording_url,
            "ai_reflection_questions": ai_reflection_questions,
            "ai_artwork_regeneration_count": ai_artwork_regeneration_count,
        }.items():
            setattr(dream_entries_edited_record, key, value)

        db.commit()

        db.refresh(dream_entries_edited_record)

        dream_entries_edited_record = (
            dream_entries_edited_record.to_dict()
            if hasattr(dream_entries_edited_record, "to_dict")
            else vars(dream_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dream_entries_edited_record": dream_entries_edited_record},
    }
    return res


async def delete_dream_entries_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DreamEntries)
    query = query.filter(and_(models.DreamEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        dream_entries_deleted = record_to_delete.to_dict()
    else:
        dream_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dream_entries_deleted": dream_entries_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(
    request: Request,
    db: Session,
):

    # get auth header

    try:
        auth_header = request.headers.get("authorization")
        auth_header = (
            auth_header[7:]
            if auth_header and auth_header.lower().startswith("bearer ")
            else auth_header
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """zfeIGyPVxSaiQFes06ca4PNPRMJWtPwH_D8qAMSh6h0=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
