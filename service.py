from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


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


async def get_organizations(request: Request, db: Session):

    query = db.query(models.Organizations)

    organizations_all = query.all()
    organizations_all = (
        [new_data.to_dict() for new_data in organizations_all]
        if organizations_all
        else organizations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"organizations_all": organizations_all},
    }
    return res


async def get_organizations_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Organizations)
    query = query.filter(and_(models.Organizations.id == id))

    organizations_one = query.first()

    organizations_one = (
        (
            organizations_one.to_dict()
            if hasattr(organizations_one, "to_dict")
            else vars(organizations_one)
        )
        if organizations_one
        else organizations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"organizations_one": organizations_one},
    }
    return res


async def post_organizations(
    request: Request,
    db: Session,
    raw_data: schemas.PostOrganizations,
):
    name: str = raw_data.name
    plan_tier: str = raw_data.plan_tier
    page_config: str = raw_data.page_config
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "plan_tier": plan_tier,
        "page_config": page_config,
        "created_at_dt": created_at_dt,
    }
    new_organizations = models.Organizations(**record_to_be_added)
    db.add(new_organizations)
    db.commit()
    # db.refresh(new_organizations)
    organizations_inserted_record = new_organizations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"organizations_inserted_record": organizations_inserted_record},
    }
    return res


async def put_organizations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOrganizationsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    plan_tier: str = raw_data.plan_tier
    page_config: str = raw_data.page_config
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Organizations)
    query = query.filter(and_(models.Organizations.id == id))
    organizations_edited_record = query.first()

    if organizations_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "plan_tier": plan_tier,
            "page_config": page_config,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(organizations_edited_record, key, value)

        db.commit()

        # db.refresh(organizations_edited_record)

        organizations_edited_record = (
            organizations_edited_record.to_dict()
            if hasattr(organizations_edited_record, "to_dict")
            else vars(organizations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"organizations_edited_record": organizations_edited_record},
    }
    return res


async def get_leads(request: Request, db: Session):

    query = db.query(models.Leads)

    leads_all = query.all()
    leads_all = (
        [new_data.to_dict() for new_data in leads_all] if leads_all else leads_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_all": leads_all},
    }
    return res


async def get_leads_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))

    leads_one = query.first()

    leads_one = (
        (leads_one.to_dict() if hasattr(leads_one, "to_dict") else vars(leads_one))
        if leads_one
        else leads_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_one": leads_one},
    }
    return res


async def post_leads(
    request: Request,
    db: Session,
    raw_data: schemas.PostLeads,
):
    organization_id: Union[int, float] = raw_data.organization_id
    email: str = raw_data.email
    name: str = raw_data.name
    status: str = raw_data.status
    captured_at_dt: str = convert_to_datetime(raw_data.captured_at_dt)

    record_to_be_added = {
        "name": name,
        "email": email,
        "status": status,
        "captured_at_dt": captured_at_dt,
        "organization_id": organization_id,
    }
    new_leads = models.Leads(**record_to_be_added)
    db.add(new_leads)
    db.commit()
    # db.refresh(new_leads)
    leads_inserted_record = new_leads.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_inserted_record": leads_inserted_record},
    }
    return res


async def put_leads_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLeadsId,
):
    id: Union[int, float] = raw_data.id
    organization_id: Union[int, float] = raw_data.organization_id
    email: str = raw_data.email
    name: str = raw_data.name
    status: str = raw_data.status
    captured_at_dt: str = convert_to_datetime(raw_data.captured_at_dt)

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))
    leads_edited_record = query.first()

    if leads_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "status": status,
            "captured_at_dt": captured_at_dt,
            "organization_id": organization_id,
        }.items():
            setattr(leads_edited_record, key, value)

        db.commit()

        # db.refresh(leads_edited_record)

        leads_edited_record = (
            leads_edited_record.to_dict()
            if hasattr(leads_edited_record, "to_dict")
            else vars(leads_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_edited_record": leads_edited_record},
    }
    return res


async def delete_leads_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leads_deleted = record_to_delete.to_dict()
    else:
        leads_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_deleted": leads_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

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


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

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
    organization_id: Union[int, float] = raw_data.organization_id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
        "organization_id": organization_id,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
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
    id: Union[int, float] = raw_data.id
    organization_id: Union[int, float] = raw_data.organization_id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
            "organization_id": organization_id,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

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


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def get_metric_snapshots(request: Request, db: Session):

    query = db.query(models.MetricSnapshots)

    metric_snapshots_all = query.all()
    metric_snapshots_all = (
        [new_data.to_dict() for new_data in metric_snapshots_all]
        if metric_snapshots_all
        else metric_snapshots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"metric_snapshots_all": metric_snapshots_all},
    }
    return res


async def get_metric_snapshots_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.MetricSnapshots)
    query = query.filter(and_(models.MetricSnapshots.id == id))

    metric_snapshots_one = query.first()

    metric_snapshots_one = (
        (
            metric_snapshots_one.to_dict()
            if hasattr(metric_snapshots_one, "to_dict")
            else vars(metric_snapshots_one)
        )
        if metric_snapshots_one
        else metric_snapshots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"metric_snapshots_one": metric_snapshots_one},
    }
    return res


async def post_metric_snapshots(
    request: Request,
    db: Session,
    raw_data: schemas.PostMetricSnapshots,
):
    organization_id: Union[int, float] = raw_data.organization_id
    snapshot_date_dt: str = convert_to_datetime(raw_data.snapshot_date_dt)
    mrr: float = raw_data.mrr
    active_users: Union[int, float] = raw_data.active_users
    new_signups: Union[int, float] = raw_data.new_signups

    record_to_be_added = {
        "mrr": mrr,
        "new_signups": new_signups,
        "active_users": active_users,
        "organization_id": organization_id,
        "snapshot_date_dt": snapshot_date_dt,
    }
    new_metric_snapshots = models.MetricSnapshots(**record_to_be_added)
    db.add(new_metric_snapshots)
    db.commit()
    # db.refresh(new_metric_snapshots)
    metric_snapshots_inserted_record = new_metric_snapshots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"metric_snapshots_inserted_record": metric_snapshots_inserted_record},
    }
    return res


async def put_metric_snapshots_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMetricSnapshotsId,
):
    id: Union[int, float] = raw_data.id
    organization_id: Union[int, float] = raw_data.organization_id
    snapshot_date_dt: str = convert_to_datetime(raw_data.snapshot_date_dt)
    mrr: float = raw_data.mrr
    active_users: Union[int, float] = raw_data.active_users
    new_signups: Union[int, float] = raw_data.new_signups

    query = db.query(models.MetricSnapshots)
    query = query.filter(and_(models.MetricSnapshots.id == id))
    metric_snapshots_edited_record = query.first()

    if metric_snapshots_edited_record:
        for key, value in {
            "id": id,
            "mrr": mrr,
            "new_signups": new_signups,
            "active_users": active_users,
            "organization_id": organization_id,
            "snapshot_date_dt": snapshot_date_dt,
        }.items():
            setattr(metric_snapshots_edited_record, key, value)

        db.commit()

        # db.refresh(metric_snapshots_edited_record)

        metric_snapshots_edited_record = (
            metric_snapshots_edited_record.to_dict()
            if hasattr(metric_snapshots_edited_record, "to_dict")
            else vars(metric_snapshots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"metric_snapshots_edited_record": metric_snapshots_edited_record},
    }
    return res


async def delete_metric_snapshots_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MetricSnapshots)
    query = query.filter(and_(models.MetricSnapshots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        metric_snapshots_deleted = record_to_delete.to_dict()
    else:
        metric_snapshots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"metric_snapshots_deleted": metric_snapshots_deleted},
    }
    return res


async def delete_organizations_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Organizations)
    query = query.filter(and_(models.Organizations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        organizations_deleted = record_to_delete.to_dict()
    else:
        organizations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"organizations_deleted": organizations_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    # define client

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        request_token = param_obj.get("token", "no-token-received-from-backend")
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


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    id: Union[int, float] = raw_data.id
    organization_id: Union[int, float] = raw_data.organization_id
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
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

    record_to_be_added = {
        "id": id,
        "role": role,
        "email": email,
        "password": encrypt_pass,
        "created_at_dt": created_at_dt,
        "organization_id": organization_id,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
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

        password_hash = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash)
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

    secret_key = """UtEYzanRpCLa6HjUKoF5QpUtnlQgu0S2bh5XsSszI7Q="""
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


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJhaXNoOTg4OUB5b3BtYWlsLmNvbSIsICJ1c2VyX2lkIjogImU4NmY1YTUwMWE3NjQ3YThhOWM5ZGYwOTExZGI1ZTBkIiwgIm9yZ19pZCI6ICJOQSIsICJzdGF0ZSI6ICJzaWdudXAiLCAicm9sZV9uYW1lIjogIk5BIiwgInJvbGVfaWQiOiAiTkEiLCAicGxhbl9pZCI6ICIxMDEiLCAiYWNjb3VudF92ZXJpZmllZCI6ICIxIiwgImFjY291bnRfc3RhdHVzIjogIjAiLCAidXNlcl9uYW1lIjogImU4NmY1YTUwMWE3NjQ3YThhOWM5ZGYwOTExZGI1ZTBkIiwgInNpZ251cF9xdWVzdGlvbiI6IDAsICJ0b2tlbl9saW1pdCI6IG51bGwsICJ0b2tlbl90eXBlIjogImFjY2VzcyIsICJleHAiOiAxNzc1MDM3MDg4LCAiZXhwaXJ5X3RpbWUiOiAxNzc1MDM3MDg4fdcdL5GczhjIyK-x0XHpcrr1UiNlRxSU48ItdHLXWgqenOA4tRw_vZZO8IfJzCfMlRoym8pPHm3I4B96fpwcEwI",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://api-release.beemerbenzbentley.site/sigma/api/v1/sso/auth/google/login?collection_id=coll_c1f94a0e9e194fa88cc7ce94df887b31",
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
