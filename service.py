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


async def get_milestones(request: Request, db: Session):

    query = db.query(models.Milestones)

    milestones_all = query.all()
    milestones_all = (
        [new_data.to_dict() for new_data in milestones_all]
        if milestones_all
        else milestones_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milestones_all": milestones_all},
    }
    return res


async def get_milestones_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Milestones)
    query = query.filter(and_(models.Milestones.id == id))

    milestones_one = query.first()

    milestones_one = (
        (
            milestones_one.to_dict()
            if hasattr(milestones_one, "to_dict")
            else vars(milestones_one)
        )
        if milestones_one
        else milestones_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milestones_one": milestones_one},
    }
    return res


async def post_milestones(
    request: Request,
    db: Session,
    raw_data: schemas.PostMilestones,
):
    cat_id: Union[int, float] = raw_data.cat_id
    title: str = raw_data.title
    event_date_dt: str = convert_to_datetime(raw_data.event_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "cat_id": cat_id,
        "created_at_dt": created_at_dt,
        "event_date_dt": event_date_dt,
    }
    new_milestones = models.Milestones(**record_to_be_added)
    db.add(new_milestones)
    db.commit()
    db.refresh(new_milestones)
    milestones_inserted_record = new_milestones.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milestones_inserted_record": milestones_inserted_record},
    }
    return res


async def put_milestones_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMilestonesId,
):
    id: Union[int, float] = raw_data.id
    cat_id: Union[int, float] = raw_data.cat_id
    title: str = raw_data.title
    event_date_dt: str = convert_to_datetime(raw_data.event_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Milestones)
    query = query.filter(and_(models.Milestones.id == id))
    milestones_edited_record = query.first()

    if milestones_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "cat_id": cat_id,
            "created_at_dt": created_at_dt,
            "event_date_dt": event_date_dt,
        }.items():
            setattr(milestones_edited_record, key, value)

        db.commit()

        db.refresh(milestones_edited_record)

        milestones_edited_record = (
            milestones_edited_record.to_dict()
            if hasattr(milestones_edited_record, "to_dict")
            else vars(milestones_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milestones_edited_record": milestones_edited_record},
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
    id: Union[int, float] = raw_data.id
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


async def delete_milestones_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Milestones)
    query = query.filter(and_(models.Milestones.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        milestones_deleted = record_to_delete.to_dict()
    else:
        milestones_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milestones_deleted": milestones_deleted},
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


async def get_cats(request: Request, db: Session):

    query = db.query(models.Cats)

    cats_all = query.all()
    cats_all = [new_data.to_dict() for new_data in cats_all] if cats_all else cats_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cats_all": cats_all},
    }
    return res


async def get_cats_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Cats)
    query = query.filter(and_(models.Cats.id == id))

    cats_one = query.first()

    cats_one = (
        (cats_one.to_dict() if hasattr(cats_one, "to_dict") else vars(cats_one))
        if cats_one
        else cats_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cats_one": cats_one},
    }
    return res


async def post_cats(
    request: Request,
    db: Session,
    raw_data: schemas.PostCats,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    breed: str = raw_data.breed
    birth_date_dt: str = convert_to_datetime(raw_data.birth_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "breed": breed,
        "user_id": user_id,
        "birth_date_dt": birth_date_dt,
        "created_at_dt": created_at_dt,
    }
    new_cats = models.Cats(**record_to_be_added)
    db.add(new_cats)
    db.commit()
    db.refresh(new_cats)
    cats_inserted_record = new_cats.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cats_inserted_record": cats_inserted_record},
    }
    return res


async def put_cats_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCatsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    breed: str = raw_data.breed
    birth_date_dt: str = convert_to_datetime(raw_data.birth_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Cats)
    query = query.filter(and_(models.Cats.id == id))
    cats_edited_record = query.first()

    if cats_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "breed": breed,
            "user_id": user_id,
            "birth_date_dt": birth_date_dt,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(cats_edited_record, key, value)

        db.commit()

        db.refresh(cats_edited_record)

        cats_edited_record = (
            cats_edited_record.to_dict()
            if hasattr(cats_edited_record, "to_dict")
            else vars(cats_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cats_edited_record": cats_edited_record},
    }
    return res


async def delete_cats_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Cats)
    query = query.filter(and_(models.Cats.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        cats_deleted = record_to_delete.to_dict()
    else:
        cats_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cats_deleted": cats_deleted},
    }
    return res


async def get_traits(request: Request, db: Session):

    query = db.query(models.Traits)

    traits_all = query.all()
    traits_all = (
        [new_data.to_dict() for new_data in traits_all] if traits_all else traits_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"traits_all": traits_all},
    }
    return res


async def get_traits_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Traits)
    query = query.filter(and_(models.Traits.id == id))

    traits_one = query.first()

    traits_one = (
        (traits_one.to_dict() if hasattr(traits_one, "to_dict") else vars(traits_one))
        if traits_one
        else traits_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"traits_one": traits_one},
    }
    return res


async def post_traits(
    request: Request,
    db: Session,
    raw_data: schemas.PostTraits,
):
    cat_id: Union[int, float] = raw_data.cat_id
    category: str = raw_data.category
    value: str = raw_data.value
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "value": value,
        "cat_id": cat_id,
        "category": category,
        "created_at_dt": created_at_dt,
    }
    new_traits = models.Traits(**record_to_be_added)
    db.add(new_traits)
    db.commit()
    db.refresh(new_traits)
    traits_inserted_record = new_traits.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"traits_inserted_record": traits_inserted_record},
    }
    return res


async def put_traits_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTraitsId,
):
    id: Union[int, float] = raw_data.id
    cat_id: Union[int, float] = raw_data.cat_id
    category: str = raw_data.category
    value: str = raw_data.value
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Traits)
    query = query.filter(and_(models.Traits.id == id))
    traits_edited_record = query.first()

    if traits_edited_record:
        for key, value in {
            "id": id,
            "value": value,
            "cat_id": cat_id,
            "category": category,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(traits_edited_record, key, value)

        db.commit()

        db.refresh(traits_edited_record)

        traits_edited_record = (
            traits_edited_record.to_dict()
            if hasattr(traits_edited_record, "to_dict")
            else vars(traits_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"traits_edited_record": traits_edited_record},
    }
    return res


async def delete_traits_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Traits)
    query = query.filter(and_(models.Traits.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        traits_deleted = record_to_delete.to_dict()
    else:
        traits_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"traits_deleted": traits_deleted},
    }
    return res


async def get_photos(request: Request, db: Session):

    query = db.query(models.Photos)

    photos_all = query.all()
    photos_all = (
        [new_data.to_dict() for new_data in photos_all] if photos_all else photos_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_all": photos_all},
    }
    return res


async def get_photos_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Photos)
    query = query.filter(and_(models.Photos.id == id))

    photos_one = query.first()

    photos_one = (
        (photos_one.to_dict() if hasattr(photos_one, "to_dict") else vars(photos_one))
        if photos_one
        else photos_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_one": photos_one},
    }
    return res


async def post_photos(
    request: Request,
    db: Session,
    raw_data: schemas.PostPhotos,
):
    cat_id: Union[int, float] = raw_data.cat_id
    image_url: str = raw_data.image_url
    caption: str = raw_data.caption
    is_hero: Union[int, float] = raw_data.is_hero
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "cat_id": cat_id,
        "caption": caption,
        "is_hero": is_hero,
        "image_url": image_url,
        "created_at_dt": created_at_dt,
    }
    new_photos = models.Photos(**record_to_be_added)
    db.add(new_photos)
    db.commit()
    db.refresh(new_photos)
    photos_inserted_record = new_photos.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_inserted_record": photos_inserted_record},
    }
    return res


async def put_photos_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPhotosId,
):
    id: Union[int, float] = raw_data.id
    cat_id: Union[int, float] = raw_data.cat_id
    image_url: str = raw_data.image_url
    caption: str = raw_data.caption
    is_hero: Union[int, float] = raw_data.is_hero
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Photos)
    query = query.filter(and_(models.Photos.id == id))
    photos_edited_record = query.first()

    if photos_edited_record:
        for key, value in {
            "id": id,
            "cat_id": cat_id,
            "caption": caption,
            "is_hero": is_hero,
            "image_url": image_url,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(photos_edited_record, key, value)

        db.commit()

        db.refresh(photos_edited_record)

        photos_edited_record = (
            photos_edited_record.to_dict()
            if hasattr(photos_edited_record, "to_dict")
            else vars(photos_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_edited_record": photos_edited_record},
    }
    return res


async def delete_photos_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Photos)
    query = query.filter(and_(models.Photos.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        photos_deleted = record_to_delete.to_dict()
    else:
        photos_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_deleted": photos_deleted},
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
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJuaXRuaXRhYmJzYWxpQGdtYWlsLmNvbSIsICJ1c2VyX2lkIjogIjRkNTY2NzIyNjhkYzRhYzY4NTA3ZGJkZWZjYWY5MTVhIiwgIm9yZ19pZCI6ICJOQSIsICJzdGF0ZSI6ICJzaWdudXAiLCAicm9sZV9uYW1lIjogIk5BIiwgInJvbGVfaWQiOiAiTkEiLCAicGxhbl9pZCI6ICIxMTQiLCAiYWNjb3VudF92ZXJpZmllZCI6ICIxIiwgImFjY291bnRfc3RhdHVzIjogIjAiLCAidXNlcl9uYW1lIjogIkFCQlNBTEkiLCAic2lnbnVwX3F1ZXN0aW9uIjogMCwgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3Nzg0MTMyNjksICJleHBpcnlfdGltZSI6IDE3Nzg0MTMyNjl90zDCSyfG35qHAJoU6K-wGzu-AIf7-X0pjuK7R88z_bhhP9-bhMtLlMV1mufJb6qqmq9cN2e97sn6tllvH_vMBg",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_35e47b317ac14dd0a467fbb73ae623cb",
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

    secret_key = """1zb9dsvVI1yPuR_yO1RrFKHxRceqdvYyEZqOhklwPyA="""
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


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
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

    secret_key = """1zb9dsvVI1yPuR_yO1RrFKHxRceqdvYyEZqOhklwPyA="""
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


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """1zb9dsvVI1yPuR_yO1RrFKHxRceqdvYyEZqOhklwPyA=""",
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
