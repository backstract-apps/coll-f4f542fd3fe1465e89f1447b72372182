from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def post_date(db: Session, raw_data: schemas.PostDate):
    timezone: str = raw_data.timezone
    status: str = raw_data.status
    span_multiple_days: bool = raw_data.span_multiple_days
    local_date: str = raw_data.local_date
    local_time: str = raw_data.local_time
    datetime: datetime.datetime = raw_data.datetime
    date_tbd: bool = raw_data.date_tbd
    date_tba: bool = raw_data.date_tba
    time_tba: bool = raw_data.time_tba
    no_specific_time: bool = raw_data.no_specific_time

    record_to_be_added = {
        "status": status,
        "date_tba": date_tba,
        "date_tbd": date_tbd,
        "datetime": datetime,
        "time_tba": time_tba,
        "timezone": timezone,
        "local_date": local_date,
        "local_time": local_time,
        "no_specific_time": no_specific_time,
        "span_multiple_days": span_multiple_days,
    }
    new_date = models.Date(**record_to_be_added)
    db.add(new_date)
    db.commit()
    db.refresh(new_date)
    date_inserted_record = new_date.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"date_inserted_record": date_inserted_record},
    }
    return res


async def get_image(db: Session):

    query = db.query(models.Image)

    image_all = query.all()
    image_all = (
        [new_data.to_dict() for new_data in image_all] if image_all else image_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"image_all": image_all},
    }
    return res


async def post_image(db: Session, raw_data: schemas.PostImage):
    ratio: str = raw_data.ratio
    width: int = raw_data.width
    height: int = raw_data.height
    fallback: bool = raw_data.fallback

    record_to_be_added = {
        "ratio": ratio,
        "width": width,
        "height": height,
        "fallback": fallback,
    }
    new_image = models.Image(**record_to_be_added)
    db.add(new_image)
    db.commit()
    db.refresh(new_image)
    image_inserted_record = new_image.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"image_inserted_record": image_inserted_record},
    }
    return res


async def put_image_id(db: Session, raw_data: schemas.PutImageId):
    id: int = raw_data.id
    ratio: str = raw_data.ratio
    width: int = raw_data.width
    height: int = raw_data.height
    fallback: bool = raw_data.fallback
    event_id: uuid.UUID = raw_data.event_id

    query = db.query(models.Image)
    query = query.filter(and_(models.Image.id == id))
    image_edited_record = query.first()

    if image_edited_record:
        for key, value in {
            "id": id,
            "ratio": ratio,
            "width": width,
            "height": height,
            "event_id": event_id,
            "fallback": fallback,
        }.items():
            setattr(image_edited_record, key, value)

        db.commit()
        db.refresh(image_edited_record)

        image_edited_record = (
            image_edited_record.to_dict()
            if hasattr(image_edited_record, "to_dict")
            else vars(image_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"image_edited_record": image_edited_record},
    }
    return res


async def delete_image_id(db: Session, id: int):

    query = db.query(models.Image)
    query = query.filter(and_(models.Image.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        image_deleted = record_to_delete.to_dict()
    else:
        image_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"image_deleted": image_deleted},
    }
    return res


async def get_event_id(db: Session, id: int):

    query = db.query(models.Event)
    query = query.filter(and_(models.Event.id == id))

    event_one = query.first()

    event_one = (
        (event_one.to_dict() if hasattr(event_one, "to_dict") else vars(event_one))
        if event_one
        else event_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"event_one": event_one},
    }
    return res


async def put_event_id(db: Session, raw_data: schemas.PutEventId):
    id: int = raw_data.id
    name: str = raw_data.name
    type: str = raw_data.type
    url: str = raw_data.url
    locale: str = raw_data.locale
    segment: str = raw_data.segment
    genre: str = raw_data.genre
    sub_genre: str = raw_data.sub_genre
    event_type: str = raw_data.event_type
    sub_type: str = raw_data.sub_type
    min_price: str = raw_data.min_price
    max_price: str = raw_data.max_price
    currency_type: str = raw_data.currency_type
    seatmap_url: str = raw_data.seatmap_url
    safe_tix: bool = raw_data.safe_tix
    min_age: int = raw_data.min_age
    ticket_limit: str = raw_data.ticket_limit
    accessibility_limit: str = raw_data.accessibility_limit
    all_inclusive_pricing: bool = raw_data.all_inclusive_pricing
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    date_id: int = raw_data.date_id
    venue_id: int = raw_data.venue_id
    event_id: uuid.UUID = raw_data.event_id
    is_trending: bool = raw_data.is_trending
    is_active: bool = raw_data.is_active

    query = db.query(models.Event)
    query = query.filter(and_(models.Event.id == id))
    event_edited_record = query.first()

    if event_edited_record:
        for key, value in {
            "id": id,
            "url": url,
            "name": name,
            "type": type,
            "genre": genre,
            "locale": locale,
            "date_id": date_id,
            "min_age": min_age,
            "segment": segment,
            "event_id": event_id,
            "safe_tix": safe_tix,
            "sub_type": sub_type,
            "venue_id": venue_id,
            "is_active": is_active,
            "max_price": max_price,
            "min_price": min_price,
            "sub_genre": sub_genre,
            "created_at": created_at,
            "event_type": event_type,
            "updated_at": updated_at,
            "is_trending": is_trending,
            "seatmap_url": seatmap_url,
            "ticket_limit": ticket_limit,
            "currency_type": currency_type,
            "accessibility_limit": accessibility_limit,
            "all_inclusive_pricing": all_inclusive_pricing,
        }.items():
            setattr(event_edited_record, key, value)

        db.commit()
        db.refresh(event_edited_record)

        event_edited_record = (
            event_edited_record.to_dict()
            if hasattr(event_edited_record, "to_dict")
            else vars(event_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"event_edited_record": event_edited_record},
    }
    return res


async def get_date_id(db: Session, id: int):

    query = db.query(models.Date)
    query = query.filter(and_(models.Date.id == id))

    date_one = query.first()

    date_one = (
        (date_one.to_dict() if hasattr(date_one, "to_dict") else vars(date_one))
        if date_one
        else date_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"date_one": date_one},
    }
    return res


async def get_date(db: Session):

    query = db.query(models.Date)

    date_all = query.all()
    date_all = [new_data.to_dict() for new_data in date_all] if date_all else date_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"date_all": date_all},
    }
    return res


async def get_user_reward(db: Session):

    query = db.query(models.UserReward)

    user_reward_all = query.all()
    user_reward_all = (
        [new_data.to_dict() for new_data in user_reward_all]
        if user_reward_all
        else user_reward_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_reward_all": user_reward_all},
    }
    return res


async def delete_reward_id(db: Session, id: int):

    query = db.query(models.Reward)
    query = query.filter(and_(models.Reward.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reward_deleted = record_to_delete.to_dict()
    else:
        reward_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reward_deleted": reward_deleted},
    }
    return res


async def get_question_master(db: Session):

    query = db.query(models.QuestionMaster)

    question_master_all = query.all()
    question_master_all = (
        [new_data.to_dict() for new_data in question_master_all]
        if question_master_all
        else question_master_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"question_master_all": question_master_all},
    }
    return res


async def get_user_survey_id(db: Session, id: int):

    query = db.query(models.UserSurvey)
    query = query.filter(and_(models.UserSurvey.id == id))

    user_survey_one = query.first()

    user_survey_one = (
        (
            user_survey_one.to_dict()
            if hasattr(user_survey_one, "to_dict")
            else vars(user_survey_one)
        )
        if user_survey_one
        else user_survey_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_survey_one": user_survey_one},
    }
    return res


async def delete_user_survey_id(db: Session, id: int):

    query = db.query(models.UserSurvey)
    query = query.filter(and_(models.UserSurvey.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_survey_deleted = record_to_delete.to_dict()
    else:
        user_survey_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_survey_deleted": user_survey_deleted},
    }
    return res


async def put_user_reward_id(db: Session, raw_data: schemas.PutUserRewardId):
    id: int = raw_data.id
    user_id: uuid.UUID = raw_data.user_id
    reward_id: uuid.UUID = raw_data.reward_id
    reward_value: int = raw_data.reward_value
    creted_at: datetime.datetime = raw_data.creted_at
    updated_at: datetime.datetime = raw_data.updated_at
    is_visible: bool = raw_data.is_visible

    query = db.query(models.UserReward)
    query = query.filter(and_(models.UserReward.id == id))
    user_reward_edited_record = query.first()

    if user_reward_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "creted_at": creted_at,
            "reward_id": reward_id,
            "is_visible": is_visible,
            "updated_at": updated_at,
            "reward_value": reward_value,
        }.items():
            setattr(user_reward_edited_record, key, value)

        db.commit()
        db.refresh(user_reward_edited_record)

        user_reward_edited_record = (
            user_reward_edited_record.to_dict()
            if hasattr(user_reward_edited_record, "to_dict")
            else vars(user_reward_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_reward_edited_record": user_reward_edited_record},
    }
    return res


async def delete_user_reward_id(db: Session, id: int):

    query = db.query(models.UserReward)
    query = query.filter(and_(models.UserReward.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_reward_deleted = record_to_delete.to_dict()
    else:
        user_reward_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_reward_deleted": user_reward_deleted},
    }
    return res


async def get_event(db: Session):

    query = db.query(models.Event)

    event_all = query.all()
    event_all = (
        [new_data.to_dict() for new_data in event_all] if event_all else event_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"event_all": event_all},
    }
    return res


async def delete_user_sessions_session_id(db: Session, session_id: int):

    query = db.query(models.UserSessions)
    query = query.filter(and_(models.UserSessions.session_id == session_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_sessions_deleted = record_to_delete.to_dict()
    else:
        user_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_sessions_deleted": user_sessions_deleted},
    }
    return res


async def put_attraction_id(db: Session, raw_data: schemas.PutAttractionId):
    id: int = raw_data.id
    name: str = raw_data.name
    url: str = raw_data.url
    event_id: uuid.UUID = raw_data.event_id

    query = db.query(models.Attraction)
    query = query.filter(and_(models.Attraction.id == id))
    attraction_edited_record = query.first()

    if attraction_edited_record:
        for key, value in {
            "id": id,
            "url": url,
            "name": name,
            "event_id": event_id,
        }.items():
            setattr(attraction_edited_record, key, value)

        db.commit()
        db.refresh(attraction_edited_record)

        attraction_edited_record = (
            attraction_edited_record.to_dict()
            if hasattr(attraction_edited_record, "to_dict")
            else vars(attraction_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attraction_edited_record": attraction_edited_record},
    }
    return res


async def delete_attraction_id(db: Session, id: int):

    query = db.query(models.Attraction)
    query = query.filter(and_(models.Attraction.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        attraction_deleted = record_to_delete.to_dict()
    else:
        attraction_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attraction_deleted": attraction_deleted},
    }
    return res


async def get_posts_like_id(db: Session, id: int):

    query = db.query(models.PostsLike)
    query = query.filter(and_(models.PostsLike.id == id))

    posts_like_one = query.first()

    posts_like_one = (
        (
            posts_like_one.to_dict()
            if hasattr(posts_like_one, "to_dict")
            else vars(posts_like_one)
        )
        if posts_like_one
        else posts_like_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_like_one": posts_like_one},
    }
    return res


async def post_posts_like(db: Session, raw_data: schemas.PostPostsLike):
    reaction_alias: str = raw_data.reaction_alias

    record_to_be_added = {"reaction_alias": reaction_alias}
    new_posts_like = models.PostsLike(**record_to_be_added)
    db.add(new_posts_like)
    db.commit()
    db.refresh(new_posts_like)
    posts_like_inserted_record = new_posts_like.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_like_inserted_record": posts_like_inserted_record},
    }
    return res


async def get_venue_id(db: Session, id: int):

    query = db.query(models.Venue)
    query = query.filter(and_(models.Venue.id == id))

    venue_one = query.first()

    venue_one = (
        (venue_one.to_dict() if hasattr(venue_one, "to_dict") else vars(venue_one))
        if venue_one
        else venue_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"venue_one": venue_one},
    }
    return res


async def get_venue(db: Session):

    query = db.query(models.Venue)

    venue_all = query.all()
    venue_all = (
        [new_data.to_dict() for new_data in venue_all] if venue_all else venue_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"venue_all": venue_all},
    }
    return res


async def delete_venue_id(db: Session, id: int):

    query = db.query(models.Venue)
    query = query.filter(and_(models.Venue.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        venue_deleted = record_to_delete.to_dict()
    else:
        venue_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"venue_deleted": venue_deleted},
    }
    return res


async def put_community_users_id(db: Session, raw_data: schemas.PutCommunityUsersId):
    id: int = raw_data.id
    community_id: uuid.UUID = raw_data.community_id
    user_id: uuid.UUID = raw_data.user_id
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    blocked: bool = raw_data.blocked

    query = db.query(models.CommunityUsers)
    query = query.filter(and_(models.CommunityUsers.id == id))
    community_users_edited_record = query.first()

    if community_users_edited_record:
        for key, value in {
            "id": id,
            "blocked": blocked,
            "user_id": user_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "community_id": community_id,
        }.items():
            setattr(community_users_edited_record, key, value)

        db.commit()
        db.refresh(community_users_edited_record)

        community_users_edited_record = (
            community_users_edited_record.to_dict()
            if hasattr(community_users_edited_record, "to_dict")
            else vars(community_users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"community_users_edited_record": community_users_edited_record},
    }
    return res


async def delete_community_users_id(db: Session, id: int):

    query = db.query(models.CommunityUsers)
    query = query.filter(and_(models.CommunityUsers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        community_users_deleted = record_to_delete.to_dict()
    else:
        community_users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"community_users_deleted": community_users_deleted},
    }
    return res


async def get_posts_id(db: Session, id: int):

    query = db.query(models.Posts)
    query = query.filter(and_(models.Posts.id == id))

    posts_one = query.first()

    posts_one = (
        (posts_one.to_dict() if hasattr(posts_one, "to_dict") else vars(posts_one))
        if posts_one
        else posts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_one": posts_one},
    }
    return res


async def post_posts(db: Session, raw_data: schemas.PostPosts):
    post_id: uuid.UUID = raw_data.post_id
    caption: str = raw_data.caption
    image: str = raw_data.image
    status_alias: str = raw_data.status_alias
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    post_type: str = raw_data.post_type
    ref_event_id: str = raw_data.ref_event_id

    record_to_be_added = {
        "image": image,
        "caption": caption,
        "post_id": post_id,
        "post_type": post_type,
        "created_at": created_at,
        "updated_at": updated_at,
        "ref_event_id": ref_event_id,
        "status_alias": status_alias,
    }
    new_posts = models.Posts(**record_to_be_added)
    db.add(new_posts)
    db.commit()
    db.refresh(new_posts)
    posts_inserted_record = new_posts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_inserted_record": posts_inserted_record},
    }
    return res


async def put_posts_id(db: Session, raw_data: schemas.PutPostsId):
    id: int = raw_data.id
    post_id: uuid.UUID = raw_data.post_id
    community_id: uuid.UUID = raw_data.community_id
    user_id: uuid.UUID = raw_data.user_id
    caption: str = raw_data.caption
    image: str = raw_data.image
    status_alias: str = raw_data.status_alias
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    post_type: str = raw_data.post_type
    ref_event_id: str = raw_data.ref_event_id

    query = db.query(models.Posts)
    query = query.filter(and_(models.Posts.id == id))
    posts_edited_record = query.first()

    if posts_edited_record:
        for key, value in {
            "id": id,
            "image": image,
            "caption": caption,
            "post_id": post_id,
            "user_id": user_id,
            "post_type": post_type,
            "created_at": created_at,
            "updated_at": updated_at,
            "community_id": community_id,
            "ref_event_id": ref_event_id,
            "status_alias": status_alias,
        }.items():
            setattr(posts_edited_record, key, value)

        db.commit()
        db.refresh(posts_edited_record)

        posts_edited_record = (
            posts_edited_record.to_dict()
            if hasattr(posts_edited_record, "to_dict")
            else vars(posts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_edited_record": posts_edited_record},
    }
    return res


async def get_community_users(db: Session):

    query = db.query(models.CommunityUsers)

    community_users_all = query.all()
    community_users_all = (
        [new_data.to_dict() for new_data in community_users_all]
        if community_users_all
        else community_users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"community_users_all": community_users_all},
    }
    return res


async def delete_posts_like_id(db: Session, id: int):

    query = db.query(models.PostsLike)
    query = query.filter(and_(models.PostsLike.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        posts_like_deleted = record_to_delete.to_dict()
    else:
        posts_like_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_like_deleted": posts_like_deleted},
    }
    return res


async def put_user_bucketlist_id(db: Session, raw_data: schemas.PutUserBucketlistId):
    user_id: uuid.UUID = raw_data.user_id
    event_id: uuid.UUID = raw_data.event_id
    has_booked: bool = raw_data.has_booked
    booked_time: datetime.datetime = raw_data.booked_time
    created_at: datetime.datetime = raw_data.created_at
    id: int = raw_data.id

    query = db.query(models.UserBucketlist)
    query = query.filter(and_(models.UserBucketlist.id == id))
    user_bucketlist_edited_record = query.first()

    if user_bucketlist_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "event_id": event_id,
            "created_at": created_at,
            "has_booked": has_booked,
            "booked_time": booked_time,
        }.items():
            setattr(user_bucketlist_edited_record, key, value)

        db.commit()
        db.refresh(user_bucketlist_edited_record)

        user_bucketlist_edited_record = (
            user_bucketlist_edited_record.to_dict()
            if hasattr(user_bucketlist_edited_record, "to_dict")
            else vars(user_bucketlist_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_bucketlist_edited_record": user_bucketlist_edited_record},
    }
    return res


async def get_posts(db: Session):

    query = db.query(models.Posts)

    posts_all = query.all()
    posts_all = (
        [new_data.to_dict() for new_data in posts_all] if posts_all else posts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_all": posts_all},
    }
    return res


async def get_reward(db: Session):

    query = db.query(models.Reward)

    reward_all = query.all()
    reward_all = (
        [new_data.to_dict() for new_data in reward_all] if reward_all else reward_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reward_all": reward_all},
    }
    return res


async def put_date_id(db: Session, raw_data: schemas.PutDateId):
    id: int = raw_data.id
    timezone: str = raw_data.timezone
    status: str = raw_data.status
    span_multiple_days: bool = raw_data.span_multiple_days
    local_date: str = raw_data.local_date
    local_time: str = raw_data.local_time
    datetime: datetime.datetime = raw_data.datetime
    date_tbd: bool = raw_data.date_tbd
    date_tba: bool = raw_data.date_tba
    time_tba: bool = raw_data.time_tba
    no_specific_time: bool = raw_data.no_specific_time

    query = db.query(models.Date)
    query = query.filter(and_(models.Date.id == id))
    date_edited_record = query.first()

    if date_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "date_tba": date_tba,
            "date_tbd": date_tbd,
            "datetime": datetime,
            "time_tba": time_tba,
            "timezone": timezone,
            "local_date": local_date,
            "local_time": local_time,
            "no_specific_time": no_specific_time,
            "span_multiple_days": span_multiple_days,
        }.items():
            setattr(date_edited_record, key, value)

        db.commit()
        db.refresh(date_edited_record)

        date_edited_record = (
            date_edited_record.to_dict()
            if hasattr(date_edited_record, "to_dict")
            else vars(date_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"date_edited_record": date_edited_record},
    }
    return res


async def delete_posts_id(db: Session, id: int):

    query = db.query(models.Posts)
    query = query.filter(and_(models.Posts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        posts_deleted = record_to_delete.to_dict()
    else:
        posts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_deleted": posts_deleted},
    }
    return res


async def get_user_survey(db: Session):

    query = db.query(models.UserSurvey)

    user_survey_all = query.all()
    user_survey_all = (
        [new_data.to_dict() for new_data in user_survey_all]
        if user_survey_all
        else user_survey_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_survey_all": user_survey_all},
    }
    return res


async def post_user_survey(db: Session, raw_data: schemas.PostUserSurvey):
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    question_id: int = raw_data.question_id
    answer_id: int = raw_data.answer_id

    record_to_be_added = {
        "answer_id": answer_id,
        "created_at": created_at,
        "updated_at": updated_at,
        "question_id": question_id,
    }
    new_user_survey = models.UserSurvey(**record_to_be_added)
    db.add(new_user_survey)
    db.commit()
    db.refresh(new_user_survey)
    user_survey_inserted_record = new_user_survey.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_survey_inserted_record": user_survey_inserted_record},
    }
    return res


async def get_post_comments(db: Session):

    query = db.query(models.PostComments)

    post_comments_all = query.all()
    post_comments_all = (
        [new_data.to_dict() for new_data in post_comments_all]
        if post_comments_all
        else post_comments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_comments_all": post_comments_all},
    }
    return res


async def get_communities_id(db: Session, id: int):

    query = db.query(models.Communities)
    query = query.filter(and_(models.Communities.id == id))

    communities_one = query.first()

    communities_one = (
        (
            communities_one.to_dict()
            if hasattr(communities_one, "to_dict")
            else vars(communities_one)
        )
        if communities_one
        else communities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"communities_one": communities_one},
    }
    return res


async def post_user_events(db: Session, raw_data: schemas.PostUserEvents):
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {"created_at": created_at, "updated_at": updated_at}
    new_user_events = models.UserEvents(**record_to_be_added)
    db.add(new_user_events)
    db.commit()
    db.refresh(new_user_events)
    user_events_inserted_record = new_user_events.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_events_inserted_record": user_events_inserted_record},
    }
    return res


async def get_communities(db: Session):

    query = db.query(models.Communities)

    communities_all = query.all()
    communities_all = (
        [new_data.to_dict() for new_data in communities_all]
        if communities_all
        else communities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"communities_all": communities_all},
    }
    return res


async def get_user(db: Session):

    query = db.query(models.User)

    user_all = query.all()
    user_all = [new_data.to_dict() for new_data in user_all] if user_all else user_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_all": user_all},
    }
    return res


async def post_user_sessions(db: Session, raw_data: schemas.PostUserSessions):
    session_id: str = raw_data.session_id
    user_id: uuid.UUID = raw_data.user_id
    device_type: str = raw_data.device_type
    device_id: str = raw_data.device_id
    app_version: str = raw_data.app_version
    os_version: str = raw_data.os_version
    access_token: str = raw_data.access_token
    refresh_token: str = raw_data.refresh_token
    ip_address: str = raw_data.ip_address
    user_agent: str = raw_data.user_agent
    location: str = raw_data.location
    login_time: datetime.datetime = raw_data.login_time
    last_activity: datetime.datetime = raw_data.last_activity
    expiration_time: datetime.datetime = raw_data.expiration_time
    status: str = raw_data.status
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "location": location,
        "device_id": device_id,
        "created_at": created_at,
        "ip_address": ip_address,
        "login_time": login_time,
        "os_version": os_version,
        "session_id": session_id,
        "updated_at": updated_at,
        "user_agent": user_agent,
        "app_version": app_version,
        "device_type": device_type,
        "access_token": access_token,
        "last_activity": last_activity,
        "refresh_token": refresh_token,
        "expiration_time": expiration_time,
    }
    new_user_sessions = models.UserSessions(**record_to_be_added)
    db.add(new_user_sessions)
    db.commit()
    db.refresh(new_user_sessions)
    user_sessions_inserted_record = new_user_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_sessions_inserted_record": user_sessions_inserted_record},
    }
    return res


async def get_user_events(db: Session):

    query = db.query(models.UserEvents)

    user_events_all = query.all()
    user_events_all = (
        [new_data.to_dict() for new_data in user_events_all]
        if user_events_all
        else user_events_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_events_all": user_events_all},
    }
    return res


async def get_image_id(db: Session, id: int):

    query = db.query(models.Image)
    query = query.filter(and_(models.Image.id == id))

    image_one = query.first()

    image_one = (
        (image_one.to_dict() if hasattr(image_one, "to_dict") else vars(image_one))
        if image_one
        else image_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"image_one": image_one},
    }
    return res


async def get_user_reward_id(db: Session, id: int):

    query = db.query(models.UserReward)
    query = query.filter(and_(models.UserReward.id == id))

    user_reward_one = query.first()

    user_reward_one = (
        (
            user_reward_one.to_dict()
            if hasattr(user_reward_one, "to_dict")
            else vars(user_reward_one)
        )
        if user_reward_one
        else user_reward_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_reward_one": user_reward_one},
    }
    return res


async def get_posts_like(db: Session):

    query = db.query(models.PostsLike)

    posts_like_all = query.all()
    posts_like_all = (
        [new_data.to_dict() for new_data in posts_like_all]
        if posts_like_all
        else posts_like_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_like_all": posts_like_all},
    }
    return res


async def get_user_bucketlist(db: Session):

    query = db.query(models.UserBucketlist)

    user_bucketlist_all = query.all()
    user_bucketlist_all = (
        [new_data.to_dict() for new_data in user_bucketlist_all]
        if user_bucketlist_all
        else user_bucketlist_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_bucketlist_all": user_bucketlist_all},
    }
    return res


async def post_communities(db: Session, raw_data: schemas.PostCommunities):
    community_id: uuid.UUID = raw_data.community_id
    name: str = raw_data.name
    description: str = raw_data.description
    image: str = raw_data.image
    category: str = raw_data.category
    type: str = raw_data.type
    status_alias: str = raw_data.status_alias
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    is_active: bool = raw_data.is_active

    record_to_be_added = {
        "name": name,
        "type": type,
        "image": image,
        "category": category,
        "is_active": is_active,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
        "community_id": community_id,
        "status_alias": status_alias,
    }
    new_communities = models.Communities(**record_to_be_added)
    db.add(new_communities)
    db.commit()
    db.refresh(new_communities)
    communities_inserted_record = new_communities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"communities_inserted_record": communities_inserted_record},
    }
    return res


async def get_user_sessions(db: Session):

    query = db.query(models.UserSessions)

    user_sessions_all = query.all()
    user_sessions_all = (
        [new_data.to_dict() for new_data in user_sessions_all]
        if user_sessions_all
        else user_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_sessions_all": user_sessions_all},
    }
    return res


async def get_user_bucketlist_id(db: Session, id: int):

    query = db.query(models.UserBucketlist)
    query = query.filter(and_(models.UserBucketlist.id == id))

    user_bucketlist_one = query.first()

    user_bucketlist_one = (
        (
            user_bucketlist_one.to_dict()
            if hasattr(user_bucketlist_one, "to_dict")
            else vars(user_bucketlist_one)
        )
        if user_bucketlist_one
        else user_bucketlist_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_bucketlist_one": user_bucketlist_one},
    }
    return res


async def get_attraction(db: Session):

    query = db.query(models.Attraction)

    attraction_all = query.all()
    attraction_all = (
        [new_data.to_dict() for new_data in attraction_all]
        if attraction_all
        else attraction_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attraction_all": attraction_all},
    }
    return res


async def post_reward(db: Session, raw_data: schemas.PostReward):
    reward_id: uuid.UUID = raw_data.reward_id
    name: str = raw_data.name
    alias: str = raw_data.alias
    reward_on: str = raw_data.reward_on
    value: str = raw_data.value
    frequency: int = raw_data.frequency
    img_url: str = raw_data.img_url
    creted_at: datetime.datetime = raw_data.creted_at
    updated_at: datetime.datetime = raw_data.updated_at
    reward_type: str = raw_data.reward_type
    earn_bonus: str = raw_data.earn_bonus
    sub_description: str = raw_data.sub_description
    is_active: bool = raw_data.is_active

    record_to_be_added = {
        "name": name,
        "alias": alias,
        "value": value,
        "img_url": img_url,
        "creted_at": creted_at,
        "frequency": frequency,
        "is_active": is_active,
        "reward_id": reward_id,
        "reward_on": reward_on,
        "earn_bonus": earn_bonus,
        "updated_at": updated_at,
        "reward_type": reward_type,
        "sub_description": sub_description,
    }
    new_reward = models.Reward(**record_to_be_added)
    db.add(new_reward)
    db.commit()
    db.refresh(new_reward)
    reward_inserted_record = new_reward.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reward_inserted_record": reward_inserted_record},
    }
    return res


async def post_attraction(db: Session, raw_data: schemas.PostAttraction):
    name: str = raw_data.name
    url: str = raw_data.url

    record_to_be_added = {"url": url, "name": name}
    new_attraction = models.Attraction(**record_to_be_added)
    db.add(new_attraction)
    db.commit()
    db.refresh(new_attraction)
    attraction_inserted_record = new_attraction.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attraction_inserted_record": attraction_inserted_record},
    }
    return res


async def get_reward_id(db: Session, id: int):

    query = db.query(models.Reward)
    query = query.filter(and_(models.Reward.id == id))

    reward_one = query.first()

    reward_one = (
        (reward_one.to_dict() if hasattr(reward_one, "to_dict") else vars(reward_one))
        if reward_one
        else reward_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reward_one": reward_one},
    }
    return res


async def post_event(db: Session, raw_data: schemas.PostEvent):
    name: str = raw_data.name
    type: str = raw_data.type
    url: str = raw_data.url
    locale: str = raw_data.locale
    segment: str = raw_data.segment
    genre: str = raw_data.genre
    sub_genre: str = raw_data.sub_genre
    event_type: str = raw_data.event_type
    sub_type: str = raw_data.sub_type
    min_price: str = raw_data.min_price
    max_price: str = raw_data.max_price
    currency_type: str = raw_data.currency_type
    seatmap_url: str = raw_data.seatmap_url
    safe_tix: bool = raw_data.safe_tix
    min_age: int = raw_data.min_age
    ticket_limit: str = raw_data.ticket_limit
    accessibility_limit: str = raw_data.accessibility_limit
    all_inclusive_pricing: bool = raw_data.all_inclusive_pricing
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    date_id: int = raw_data.date_id
    venue_id: int = raw_data.venue_id
    event_id: uuid.UUID = raw_data.event_id
    is_trending: bool = raw_data.is_trending
    is_active: bool = raw_data.is_active

    record_to_be_added = {
        "url": url,
        "name": name,
        "type": type,
        "genre": genre,
        "locale": locale,
        "date_id": date_id,
        "min_age": min_age,
        "segment": segment,
        "event_id": event_id,
        "safe_tix": safe_tix,
        "sub_type": sub_type,
        "venue_id": venue_id,
        "is_active": is_active,
        "max_price": max_price,
        "min_price": min_price,
        "sub_genre": sub_genre,
        "created_at": created_at,
        "event_type": event_type,
        "updated_at": updated_at,
        "is_trending": is_trending,
        "seatmap_url": seatmap_url,
        "ticket_limit": ticket_limit,
        "currency_type": currency_type,
        "accessibility_limit": accessibility_limit,
        "all_inclusive_pricing": all_inclusive_pricing,
    }
    new_event = models.Event(**record_to_be_added)
    db.add(new_event)
    db.commit()
    db.refresh(new_event)
    event_inserted_record = new_event.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"event_inserted_record": event_inserted_record},
    }
    return res


async def post_venue(db: Session, raw_data: schemas.PostVenue):
    name: str = raw_data.name
    type: str = raw_data.type
    url: str = raw_data.url
    locale: str = raw_data.locale
    postal_code: str = raw_data.postal_code
    timezone: str = raw_data.timezone
    city: str = raw_data.city
    state: str = raw_data.state
    country: str = raw_data.country
    country_code: str = raw_data.country_code
    address_line1: str = raw_data.address_line1
    longitude: float = raw_data.longitude
    latitude: float = raw_data.latitude
    phone_number_detail: str = raw_data.phone_number_detail
    open_hours_detail: str = raw_data.open_hours_detail
    accepted_payment_detail: str = raw_data.accepted_payment_detail
    will_call_detail: str = raw_data.will_call_detail
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "url": url,
        "city": city,
        "name": name,
        "type": type,
        "state": state,
        "locale": locale,
        "country": country,
        "latitude": latitude,
        "timezone": timezone,
        "longitude": longitude,
        "created_at": created_at,
        "updated_at": updated_at,
        "postal_code": postal_code,
        "country_code": country_code,
        "address_line1": address_line1,
        "will_call_detail": will_call_detail,
        "open_hours_detail": open_hours_detail,
        "phone_number_detail": phone_number_detail,
        "accepted_payment_detail": accepted_payment_detail,
    }
    new_venue = models.Venue(**record_to_be_added)
    db.add(new_venue)
    db.commit()
    db.refresh(new_venue)
    venue_inserted_record = new_venue.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"venue_inserted_record": venue_inserted_record},
    }
    return res


async def get_question_master_id(db: Session, id: int):

    query = db.query(models.QuestionMaster)
    query = query.filter(and_(models.QuestionMaster.id == id))

    question_master_one = query.first()

    question_master_one = (
        (
            question_master_one.to_dict()
            if hasattr(question_master_one, "to_dict")
            else vars(question_master_one)
        )
        if question_master_one
        else question_master_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"question_master_one": question_master_one},
    }
    return res


async def delete_date_id(db: Session, id: int):

    query = db.query(models.Date)
    query = query.filter(and_(models.Date.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        date_deleted = record_to_delete.to_dict()
    else:
        date_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"date_deleted": date_deleted},
    }
    return res


async def delete_post_comments_id(db: Session, id: int):

    query = db.query(models.PostComments)
    query = query.filter(and_(models.PostComments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        post_comments_deleted = record_to_delete.to_dict()
    else:
        post_comments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_comments_deleted": post_comments_deleted},
    }
    return res


async def get_user_events_id(db: Session, id: int):

    query = db.query(models.UserEvents)
    query = query.filter(and_(models.UserEvents.id == id))

    user_events_one = query.first()

    user_events_one = (
        (
            user_events_one.to_dict()
            if hasattr(user_events_one, "to_dict")
            else vars(user_events_one)
        )
        if user_events_one
        else user_events_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_events_one": user_events_one},
    }
    return res


async def get_post_comments_id(db: Session, id: int):

    query = db.query(models.PostComments)
    query = query.filter(and_(models.PostComments.id == id))

    post_comments_one = query.first()

    post_comments_one = (
        (
            post_comments_one.to_dict()
            if hasattr(post_comments_one, "to_dict")
            else vars(post_comments_one)
        )
        if post_comments_one
        else post_comments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_comments_one": post_comments_one},
    }
    return res


async def post_user(db: Session, raw_data: schemas.PostUser):
    name: str = raw_data.name
    email: str = raw_data.email
    phone: str = raw_data.phone
    country_code: str = raw_data.country_code
    google_id: str = raw_data.google_id
    apple_id: str = raw_data.apple_id
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    gender: str = raw_data.gender
    last_login: datetime.datetime = raw_data.last_login
    user_avatar: str = raw_data.user_avatar
    is_blocked: bool = raw_data.is_blocked
    password: str = raw_data.password
    password_reset_token: str = raw_data.password_reset_token
    password_reset_expires: datetime.datetime = raw_data.password_reset_expires
    email_verified: bool = raw_data.email_verified
    last_password_change: datetime.datetime = raw_data.last_password_change
    id: int = raw_data.id
    streak: int = raw_data.streak

    record_to_be_added = {
        "id": id,
        "name": name,
        "email": email,
        "phone": phone,
        "gender": gender,
        "streak": streak,
        "apple_id": apple_id,
        "password": password,
        "google_id": google_id,
        "created_at": created_at,
        "is_blocked": is_blocked,
        "last_login": last_login,
        "updated_at": updated_at,
        "user_avatar": user_avatar,
        "country_code": country_code,
        "email_verified": email_verified,
        "last_password_change": last_password_change,
        "password_reset_token": password_reset_token,
        "password_reset_expires": password_reset_expires,
    }
    new_user = models.User(**record_to_be_added)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    user_inserted_record = new_user.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_inserted_record": user_inserted_record},
    }
    return res


async def put_user_user_id(db: Session, raw_data: schemas.PutUserUserId):
    user_id: uuid.UUID = raw_data.user_id
    name: str = raw_data.name
    email: str = raw_data.email
    phone: str = raw_data.phone
    country_code: str = raw_data.country_code
    google_id: str = raw_data.google_id
    apple_id: str = raw_data.apple_id
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    gender: str = raw_data.gender
    last_login: datetime.datetime = raw_data.last_login
    user_avatar: str = raw_data.user_avatar
    is_blocked: bool = raw_data.is_blocked
    password: str = raw_data.password
    password_reset_token: str = raw_data.password_reset_token
    password_reset_expires: datetime.datetime = raw_data.password_reset_expires
    email_verified: bool = raw_data.email_verified
    last_password_change: datetime.datetime = raw_data.last_password_change
    id: int = raw_data.id
    streak: int = raw_data.streak

    query = db.query(models.User)
    query = query.filter(and_(models.User.user_id == user_id))
    user_edited_record = query.first()

    if user_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "phone": phone,
            "gender": gender,
            "streak": streak,
            "user_id": user_id,
            "apple_id": apple_id,
            "password": password,
            "google_id": google_id,
            "created_at": created_at,
            "is_blocked": is_blocked,
            "last_login": last_login,
            "updated_at": updated_at,
            "user_avatar": user_avatar,
            "country_code": country_code,
            "email_verified": email_verified,
            "last_password_change": last_password_change,
            "password_reset_token": password_reset_token,
            "password_reset_expires": password_reset_expires,
        }.items():
            setattr(user_edited_record, key, value)

        db.commit()
        db.refresh(user_edited_record)

        user_edited_record = (
            user_edited_record.to_dict()
            if hasattr(user_edited_record, "to_dict")
            else vars(user_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_edited_record": user_edited_record},
    }
    return res


async def get_community_users_id(db: Session, id: int):

    query = db.query(models.CommunityUsers)
    query = query.filter(and_(models.CommunityUsers.id == id))

    community_users_one = query.first()

    community_users_one = (
        (
            community_users_one.to_dict()
            if hasattr(community_users_one, "to_dict")
            else vars(community_users_one)
        )
        if community_users_one
        else community_users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"community_users_one": community_users_one},
    }
    return res


async def post_question_master(db: Session, raw_data: schemas.PostQuestionMaster):
    type: str = raw_data.type
    question: str = raw_data.question
    status: str = raw_data.status
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    created_by: str = raw_data.created_by
    updated_by: str = raw_data.updated_by
    is_active: bool = raw_data.is_active
    min_range: int = raw_data.min_range
    max_range: int = raw_data.max_range

    record_to_be_added = {
        "type": type,
        "status": status,
        "question": question,
        "is_active": is_active,
        "max_range": max_range,
        "min_range": min_range,
        "created_at": created_at,
        "created_by": created_by,
        "updated_at": updated_at,
        "updated_by": updated_by,
    }
    new_question_master = models.QuestionMaster(**record_to_be_added)
    db.add(new_question_master)
    db.commit()
    db.refresh(new_question_master)
    question_master_inserted_record = new_question_master.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"question_master_inserted_record": question_master_inserted_record},
    }
    return res


async def put_user_sessions_session_id(
    db: Session, raw_data: schemas.PutUserSessionsSessionId
):
    session_id: str = raw_data.session_id
    user_id: uuid.UUID = raw_data.user_id
    device_type: str = raw_data.device_type
    device_id: str = raw_data.device_id
    app_version: str = raw_data.app_version
    os_version: str = raw_data.os_version
    access_token: str = raw_data.access_token
    refresh_token: str = raw_data.refresh_token
    ip_address: str = raw_data.ip_address
    user_agent: str = raw_data.user_agent
    location: str = raw_data.location
    login_time: datetime.datetime = raw_data.login_time
    last_activity: datetime.datetime = raw_data.last_activity
    expiration_time: datetime.datetime = raw_data.expiration_time
    status: str = raw_data.status
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.UserSessions)
    query = query.filter(and_(models.UserSessions.session_id == session_id))
    user_sessions_edited_record = query.first()

    if user_sessions_edited_record:
        for key, value in {
            "status": status,
            "user_id": user_id,
            "location": location,
            "device_id": device_id,
            "created_at": created_at,
            "ip_address": ip_address,
            "login_time": login_time,
            "os_version": os_version,
            "session_id": session_id,
            "updated_at": updated_at,
            "user_agent": user_agent,
            "app_version": app_version,
            "device_type": device_type,
            "access_token": access_token,
            "last_activity": last_activity,
            "refresh_token": refresh_token,
            "expiration_time": expiration_time,
        }.items():
            setattr(user_sessions_edited_record, key, value)

        db.commit()
        db.refresh(user_sessions_edited_record)

        user_sessions_edited_record = (
            user_sessions_edited_record.to_dict()
            if hasattr(user_sessions_edited_record, "to_dict")
            else vars(user_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_sessions_edited_record": user_sessions_edited_record},
    }
    return res


async def get_user_sessions_session_id(db: Session, session_id: int):

    query = db.query(models.UserSessions)
    query = query.filter(and_(models.UserSessions.session_id == session_id))

    user_sessions_one = query.first()

    user_sessions_one = (
        (
            user_sessions_one.to_dict()
            if hasattr(user_sessions_one, "to_dict")
            else vars(user_sessions_one)
        )
        if user_sessions_one
        else user_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_sessions_one": user_sessions_one},
    }
    return res


async def post_post_comments(db: Session, raw_data: schemas.PostPostComments):
    comment_id: uuid.UUID = raw_data.comment_id
    comment: str = raw_data.comment
    status_alias: str = raw_data.status_alias
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "comment": comment,
        "comment_id": comment_id,
        "created_at": created_at,
        "updated_at": updated_at,
        "status_alias": status_alias,
    }
    new_post_comments = models.PostComments(**record_to_be_added)
    db.add(new_post_comments)
    db.commit()
    db.refresh(new_post_comments)
    post_comments_inserted_record = new_post_comments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_comments_inserted_record": post_comments_inserted_record},
    }
    return res


async def delete_event_id(db: Session, id: int):

    query = db.query(models.Event)
    query = query.filter(and_(models.Event.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        event_deleted = record_to_delete.to_dict()
    else:
        event_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"event_deleted": event_deleted},
    }
    return res


async def get_user_user_id(db: Session, user_id: int):

    query = db.query(models.User)
    query = query.filter(and_(models.User.user_id == user_id))

    user_one = query.first()

    user_one = (
        (user_one.to_dict() if hasattr(user_one, "to_dict") else vars(user_one))
        if user_one
        else user_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_one": user_one},
    }
    return res


async def put_user_survey_id(db: Session, raw_data: schemas.PutUserSurveyId):
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    user_id: uuid.UUID = raw_data.user_id
    id: int = raw_data.id
    question_id: int = raw_data.question_id
    answer_id: int = raw_data.answer_id

    query = db.query(models.UserSurvey)
    query = query.filter(and_(models.UserSurvey.id == id))
    user_survey_edited_record = query.first()

    if user_survey_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "answer_id": answer_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "question_id": question_id,
        }.items():
            setattr(user_survey_edited_record, key, value)

        db.commit()
        db.refresh(user_survey_edited_record)

        user_survey_edited_record = (
            user_survey_edited_record.to_dict()
            if hasattr(user_survey_edited_record, "to_dict")
            else vars(user_survey_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_survey_edited_record": user_survey_edited_record},
    }
    return res


async def get_attraction_id(db: Session, id: int):

    query = db.query(models.Attraction)
    query = query.filter(and_(models.Attraction.id == id))

    attraction_one = query.first()

    attraction_one = (
        (
            attraction_one.to_dict()
            if hasattr(attraction_one, "to_dict")
            else vars(attraction_one)
        )
        if attraction_one
        else attraction_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attraction_one": attraction_one},
    }
    return res


async def put_user_events_id(db: Session, raw_data: schemas.PutUserEventsId):
    id: int = raw_data.id
    user_id: uuid.UUID = raw_data.user_id
    event_id: uuid.UUID = raw_data.event_id
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.UserEvents)
    query = query.filter(and_(models.UserEvents.id == id))
    user_events_edited_record = query.first()

    if user_events_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "event_id": event_id,
            "created_at": created_at,
            "updated_at": updated_at,
        }.items():
            setattr(user_events_edited_record, key, value)

        db.commit()
        db.refresh(user_events_edited_record)

        user_events_edited_record = (
            user_events_edited_record.to_dict()
            if hasattr(user_events_edited_record, "to_dict")
            else vars(user_events_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_events_edited_record": user_events_edited_record},
    }
    return res


async def post_user_reward(db: Session, raw_data: schemas.PostUserReward):
    reward_value: int = raw_data.reward_value
    creted_at: datetime.datetime = raw_data.creted_at
    updated_at: datetime.datetime = raw_data.updated_at
    is_visible: bool = raw_data.is_visible

    record_to_be_added = {
        "creted_at": creted_at,
        "is_visible": is_visible,
        "updated_at": updated_at,
        "reward_value": reward_value,
    }
    new_user_reward = models.UserReward(**record_to_be_added)
    db.add(new_user_reward)
    db.commit()
    db.refresh(new_user_reward)
    user_reward_inserted_record = new_user_reward.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_reward_inserted_record": user_reward_inserted_record},
    }
    return res


async def post_community_users(db: Session, raw_data: schemas.PostCommunityUsers):
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    blocked: bool = raw_data.blocked

    record_to_be_added = {
        "blocked": blocked,
        "created_at": created_at,
        "updated_at": updated_at,
    }
    new_community_users = models.CommunityUsers(**record_to_be_added)
    db.add(new_community_users)
    db.commit()
    db.refresh(new_community_users)
    community_users_inserted_record = new_community_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"community_users_inserted_record": community_users_inserted_record},
    }
    return res


async def delete_question_master_id(db: Session, id: int):

    query = db.query(models.QuestionMaster)
    query = query.filter(and_(models.QuestionMaster.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        question_master_deleted = record_to_delete.to_dict()
    else:
        question_master_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"question_master_deleted": question_master_deleted},
    }
    return res


async def post_user_bucketlist(db: Session, raw_data: schemas.PostUserBucketlist):
    user_id: uuid.UUID = raw_data.user_id
    event_id: uuid.UUID = raw_data.event_id
    has_booked: bool = raw_data.has_booked
    booked_time: datetime.datetime = raw_data.booked_time
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "user_id": user_id,
        "event_id": event_id,
        "created_at": created_at,
        "has_booked": has_booked,
        "booked_time": booked_time,
    }
    new_user_bucketlist = models.UserBucketlist(**record_to_be_added)
    db.add(new_user_bucketlist)
    db.commit()
    db.refresh(new_user_bucketlist)
    user_bucketlist_inserted_record = new_user_bucketlist.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_bucketlist_inserted_record": user_bucketlist_inserted_record},
    }
    return res


async def put_question_master_id(db: Session, raw_data: schemas.PutQuestionMasterId):
    type: str = raw_data.type
    question: str = raw_data.question
    status: str = raw_data.status
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    created_by: str = raw_data.created_by
    updated_by: str = raw_data.updated_by
    is_active: bool = raw_data.is_active
    min_range: int = raw_data.min_range
    max_range: int = raw_data.max_range
    id: int = raw_data.id

    query = db.query(models.QuestionMaster)
    query = query.filter(and_(models.QuestionMaster.id == id))
    question_master_edited_record = query.first()

    if question_master_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "status": status,
            "question": question,
            "is_active": is_active,
            "max_range": max_range,
            "min_range": min_range,
            "created_at": created_at,
            "created_by": created_by,
            "updated_at": updated_at,
            "updated_by": updated_by,
        }.items():
            setattr(question_master_edited_record, key, value)

        db.commit()
        db.refresh(question_master_edited_record)

        question_master_edited_record = (
            question_master_edited_record.to_dict()
            if hasattr(question_master_edited_record, "to_dict")
            else vars(question_master_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"question_master_edited_record": question_master_edited_record},
    }
    return res


async def delete_communities_id(db: Session, id: int):

    query = db.query(models.Communities)
    query = query.filter(and_(models.Communities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        communities_deleted = record_to_delete.to_dict()
    else:
        communities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"communities_deleted": communities_deleted},
    }
    return res


async def put_reward_id(db: Session, raw_data: schemas.PutRewardId):
    id: int = raw_data.id
    reward_id: uuid.UUID = raw_data.reward_id
    name: str = raw_data.name
    alias: str = raw_data.alias
    reward_on: str = raw_data.reward_on
    value: str = raw_data.value
    frequency: int = raw_data.frequency
    img_url: str = raw_data.img_url
    creted_at: datetime.datetime = raw_data.creted_at
    updated_at: datetime.datetime = raw_data.updated_at
    reward_type: str = raw_data.reward_type
    earn_bonus: str = raw_data.earn_bonus
    sub_description: str = raw_data.sub_description
    is_active: bool = raw_data.is_active

    query = db.query(models.Reward)
    query = query.filter(and_(models.Reward.id == id))
    reward_edited_record = query.first()

    if reward_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "alias": alias,
            "value": value,
            "img_url": img_url,
            "creted_at": creted_at,
            "frequency": frequency,
            "is_active": is_active,
            "reward_id": reward_id,
            "reward_on": reward_on,
            "earn_bonus": earn_bonus,
            "updated_at": updated_at,
            "reward_type": reward_type,
            "sub_description": sub_description,
        }.items():
            setattr(reward_edited_record, key, value)

        db.commit()
        db.refresh(reward_edited_record)

        reward_edited_record = (
            reward_edited_record.to_dict()
            if hasattr(reward_edited_record, "to_dict")
            else vars(reward_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reward_edited_record": reward_edited_record},
    }
    return res


async def delete_user_events_id(db: Session, id: int):

    query = db.query(models.UserEvents)
    query = query.filter(and_(models.UserEvents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_events_deleted = record_to_delete.to_dict()
    else:
        user_events_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_events_deleted": user_events_deleted},
    }
    return res


async def put_communities_id(db: Session, raw_data: schemas.PutCommunitiesId):
    id: int = raw_data.id
    community_id: uuid.UUID = raw_data.community_id
    name: str = raw_data.name
    description: str = raw_data.description
    image: str = raw_data.image
    category: str = raw_data.category
    type: str = raw_data.type
    admin_id: uuid.UUID = raw_data.admin_id
    status_alias: str = raw_data.status_alias
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    is_active: bool = raw_data.is_active

    query = db.query(models.Communities)
    query = query.filter(and_(models.Communities.id == id))
    communities_edited_record = query.first()

    if communities_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "type": type,
            "image": image,
            "admin_id": admin_id,
            "category": category,
            "is_active": is_active,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
            "community_id": community_id,
            "status_alias": status_alias,
        }.items():
            setattr(communities_edited_record, key, value)

        db.commit()
        db.refresh(communities_edited_record)

        communities_edited_record = (
            communities_edited_record.to_dict()
            if hasattr(communities_edited_record, "to_dict")
            else vars(communities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"communities_edited_record": communities_edited_record},
    }
    return res


async def put_post_comments_id(db: Session, raw_data: schemas.PutPostCommentsId):
    id: int = raw_data.id
    comment_id: uuid.UUID = raw_data.comment_id
    post_id: uuid.UUID = raw_data.post_id
    user_id: uuid.UUID = raw_data.user_id
    comment: str = raw_data.comment
    status_alias: str = raw_data.status_alias
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.PostComments)
    query = query.filter(and_(models.PostComments.id == id))
    post_comments_edited_record = query.first()

    if post_comments_edited_record:
        for key, value in {
            "id": id,
            "comment": comment,
            "post_id": post_id,
            "user_id": user_id,
            "comment_id": comment_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "status_alias": status_alias,
        }.items():
            setattr(post_comments_edited_record, key, value)

        db.commit()
        db.refresh(post_comments_edited_record)

        post_comments_edited_record = (
            post_comments_edited_record.to_dict()
            if hasattr(post_comments_edited_record, "to_dict")
            else vars(post_comments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_comments_edited_record": post_comments_edited_record},
    }
    return res


async def put_posts_like_id(db: Session, raw_data: schemas.PutPostsLikeId):
    id: int = raw_data.id
    user_id: uuid.UUID = raw_data.user_id
    post_id: uuid.UUID = raw_data.post_id
    reaction_alias: str = raw_data.reaction_alias

    query = db.query(models.PostsLike)
    query = query.filter(and_(models.PostsLike.id == id))
    posts_like_edited_record = query.first()

    if posts_like_edited_record:
        for key, value in {
            "id": id,
            "post_id": post_id,
            "user_id": user_id,
            "reaction_alias": reaction_alias,
        }.items():
            setattr(posts_like_edited_record, key, value)

        db.commit()
        db.refresh(posts_like_edited_record)

        posts_like_edited_record = (
            posts_like_edited_record.to_dict()
            if hasattr(posts_like_edited_record, "to_dict")
            else vars(posts_like_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_like_edited_record": posts_like_edited_record},
    }
    return res


async def put_venue_id(db: Session, raw_data: schemas.PutVenueId):
    id: int = raw_data.id
    name: str = raw_data.name
    type: str = raw_data.type
    url: str = raw_data.url
    locale: str = raw_data.locale
    postal_code: str = raw_data.postal_code
    timezone: str = raw_data.timezone
    city: str = raw_data.city
    state: str = raw_data.state
    country: str = raw_data.country
    country_code: str = raw_data.country_code
    address_line1: str = raw_data.address_line1
    longitude: float = raw_data.longitude
    latitude: float = raw_data.latitude
    phone_number_detail: str = raw_data.phone_number_detail
    open_hours_detail: str = raw_data.open_hours_detail
    accepted_payment_detail: str = raw_data.accepted_payment_detail
    will_call_detail: str = raw_data.will_call_detail
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.Venue)
    query = query.filter(and_(models.Venue.id == id))
    venue_edited_record = query.first()

    if venue_edited_record:
        for key, value in {
            "id": id,
            "url": url,
            "city": city,
            "name": name,
            "type": type,
            "state": state,
            "locale": locale,
            "country": country,
            "latitude": latitude,
            "timezone": timezone,
            "longitude": longitude,
            "created_at": created_at,
            "updated_at": updated_at,
            "postal_code": postal_code,
            "country_code": country_code,
            "address_line1": address_line1,
            "will_call_detail": will_call_detail,
            "open_hours_detail": open_hours_detail,
            "phone_number_detail": phone_number_detail,
            "accepted_payment_detail": accepted_payment_detail,
        }.items():
            setattr(venue_edited_record, key, value)

        db.commit()
        db.refresh(venue_edited_record)

        venue_edited_record = (
            venue_edited_record.to_dict()
            if hasattr(venue_edited_record, "to_dict")
            else vars(venue_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"venue_edited_record": venue_edited_record},
    }
    return res


async def delete_user_bucketlist_id(db: Session, id: int):

    query = db.query(models.UserBucketlist)
    query = query.filter(and_(models.UserBucketlist.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_bucketlist_deleted = record_to_delete.to_dict()
    else:
        user_bucketlist_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_bucketlist_deleted": user_bucketlist_deleted},
    }
    return res


async def delete_user_user_id(db: Session, user_id: int):

    query = db.query(models.User)
    query = query.filter(and_(models.User.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_deleted = record_to_delete.to_dict()
    else:
        user_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_deleted": user_deleted},
    }
    return res
