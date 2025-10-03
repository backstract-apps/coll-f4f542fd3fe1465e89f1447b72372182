from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('/date/')
async def post_date(raw_data: schemas.PostDate, db: Session = Depends(get_db)):
    try:
        return await service.post_date(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/image/')
async def get_image(db: Session = Depends(get_db)):
    try:
        return await service.get_image(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/image/')
async def post_image(raw_data: schemas.PostImage, db: Session = Depends(get_db)):
    try:
        return await service.post_image(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/image/id/')
async def put_image_id(raw_data: schemas.PutImageId, db: Session = Depends(get_db)):
    try:
        return await service.put_image_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/image/id/')
async def delete_image_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_image_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/event/id/')
async def get_event_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_event_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/event/id/')
async def put_event_id(raw_data: schemas.PutEventId, db: Session = Depends(get_db)):
    try:
        return await service.put_event_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/date/id/')
async def get_date_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_date_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/date/')
async def get_date(db: Session = Depends(get_db)):
    try:
        return await service.get_date(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_reward/')
async def get_user_reward(db: Session = Depends(get_db)):
    try:
        return await service.get_user_reward(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/reward/id/')
async def delete_reward_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_reward_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/question_master/')
async def get_question_master(db: Session = Depends(get_db)):
    try:
        return await service.get_question_master(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_survey/id/')
async def get_user_survey_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_user_survey_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/user_survey/id/')
async def delete_user_survey_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_user_survey_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/user_reward/id/')
async def put_user_reward_id(raw_data: schemas.PutUserRewardId, db: Session = Depends(get_db)):
    try:
        return await service.put_user_reward_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/user_reward/id/')
async def delete_user_reward_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_user_reward_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/event/')
async def get_event(db: Session = Depends(get_db)):
    try:
        return await service.get_event(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/user_sessions/session_id/')
async def delete_user_sessions_session_id(session_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_user_sessions_session_id(db, session_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/attraction/id/')
async def put_attraction_id(raw_data: schemas.PutAttractionId, db: Session = Depends(get_db)):
    try:
        return await service.put_attraction_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/attraction/id/')
async def delete_attraction_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_attraction_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/posts_like/id/')
async def get_posts_like_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_posts_like_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/posts_like/')
async def post_posts_like(raw_data: schemas.PostPostsLike, db: Session = Depends(get_db)):
    try:
        return await service.post_posts_like(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/venue/id/')
async def get_venue_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_venue_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/venue/')
async def get_venue(db: Session = Depends(get_db)):
    try:
        return await service.get_venue(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/venue/id/')
async def delete_venue_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_venue_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/community_users/id/')
async def put_community_users_id(raw_data: schemas.PutCommunityUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_community_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/community_users/id/')
async def delete_community_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_community_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/posts/id/')
async def get_posts_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_posts_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/posts/')
async def post_posts(raw_data: schemas.PostPosts, db: Session = Depends(get_db)):
    try:
        return await service.post_posts(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/posts/id/')
async def put_posts_id(raw_data: schemas.PutPostsId, db: Session = Depends(get_db)):
    try:
        return await service.put_posts_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/community_users/')
async def get_community_users(db: Session = Depends(get_db)):
    try:
        return await service.get_community_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/posts_like/id/')
async def delete_posts_like_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_posts_like_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/user_bucketlist/id/')
async def put_user_bucketlist_id(raw_data: schemas.PutUserBucketlistId, db: Session = Depends(get_db)):
    try:
        return await service.put_user_bucketlist_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/posts/')
async def get_posts(db: Session = Depends(get_db)):
    try:
        return await service.get_posts(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/reward/')
async def get_reward(db: Session = Depends(get_db)):
    try:
        return await service.get_reward(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/date/id/')
async def put_date_id(raw_data: schemas.PutDateId, db: Session = Depends(get_db)):
    try:
        return await service.put_date_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/posts/id/')
async def delete_posts_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_posts_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_survey/')
async def get_user_survey(db: Session = Depends(get_db)):
    try:
        return await service.get_user_survey(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/user_survey/')
async def post_user_survey(raw_data: schemas.PostUserSurvey, db: Session = Depends(get_db)):
    try:
        return await service.post_user_survey(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/post_comments/')
async def get_post_comments(db: Session = Depends(get_db)):
    try:
        return await service.get_post_comments(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/communities/id/')
async def get_communities_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_communities_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/user_events/')
async def post_user_events(raw_data: schemas.PostUserEvents, db: Session = Depends(get_db)):
    try:
        return await service.post_user_events(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/communities/')
async def get_communities(db: Session = Depends(get_db)):
    try:
        return await service.get_communities(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user/')
async def get_user(db: Session = Depends(get_db)):
    try:
        return await service.get_user(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/user_sessions/')
async def post_user_sessions(raw_data: schemas.PostUserSessions, db: Session = Depends(get_db)):
    try:
        return await service.post_user_sessions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_events/')
async def get_user_events(db: Session = Depends(get_db)):
    try:
        return await service.get_user_events(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/image/id/')
async def get_image_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_image_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_reward/id/')
async def get_user_reward_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_user_reward_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/posts_like/')
async def get_posts_like(db: Session = Depends(get_db)):
    try:
        return await service.get_posts_like(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_bucketlist/')
async def get_user_bucketlist(db: Session = Depends(get_db)):
    try:
        return await service.get_user_bucketlist(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/communities/')
async def post_communities(raw_data: schemas.PostCommunities, db: Session = Depends(get_db)):
    try:
        return await service.post_communities(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_sessions/')
async def get_user_sessions(db: Session = Depends(get_db)):
    try:
        return await service.get_user_sessions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_bucketlist/id/')
async def get_user_bucketlist_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_user_bucketlist_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/attraction/')
async def get_attraction(db: Session = Depends(get_db)):
    try:
        return await service.get_attraction(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/reward/')
async def post_reward(raw_data: schemas.PostReward, db: Session = Depends(get_db)):
    try:
        return await service.post_reward(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/attraction/')
async def post_attraction(raw_data: schemas.PostAttraction, db: Session = Depends(get_db)):
    try:
        return await service.post_attraction(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/reward/id/')
async def get_reward_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_reward_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/event/')
async def post_event(raw_data: schemas.PostEvent, db: Session = Depends(get_db)):
    try:
        return await service.post_event(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/venue/')
async def post_venue(raw_data: schemas.PostVenue, db: Session = Depends(get_db)):
    try:
        return await service.post_venue(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/question_master/id/')
async def get_question_master_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_question_master_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/date/id/')
async def delete_date_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_date_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/post_comments/id/')
async def delete_post_comments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_post_comments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_events/id/')
async def get_user_events_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_user_events_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/post_comments/id/')
async def get_post_comments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_post_comments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/user/')
async def post_user(raw_data: schemas.PostUser, db: Session = Depends(get_db)):
    try:
        return await service.post_user(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/user/user_id/')
async def put_user_user_id(raw_data: schemas.PutUserUserId, db: Session = Depends(get_db)):
    try:
        return await service.put_user_user_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/community_users/id/')
async def get_community_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_community_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/question_master/')
async def post_question_master(raw_data: schemas.PostQuestionMaster, db: Session = Depends(get_db)):
    try:
        return await service.post_question_master(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/user_sessions/session_id/')
async def put_user_sessions_session_id(raw_data: schemas.PutUserSessionsSessionId, db: Session = Depends(get_db)):
    try:
        return await service.put_user_sessions_session_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user_sessions/session_id/')
async def get_user_sessions_session_id(session_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_user_sessions_session_id(db, session_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/post_comments/')
async def post_post_comments(raw_data: schemas.PostPostComments, db: Session = Depends(get_db)):
    try:
        return await service.post_post_comments(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/event/id/')
async def delete_event_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_event_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user/user_id/')
async def get_user_user_id(user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_user_user_id(db, user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/user_survey/id/')
async def put_user_survey_id(raw_data: schemas.PutUserSurveyId, db: Session = Depends(get_db)):
    try:
        return await service.put_user_survey_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/attraction/id/')
async def get_attraction_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_attraction_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/user_events/id/')
async def put_user_events_id(raw_data: schemas.PutUserEventsId, db: Session = Depends(get_db)):
    try:
        return await service.put_user_events_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/user_reward/')
async def post_user_reward(raw_data: schemas.PostUserReward, db: Session = Depends(get_db)):
    try:
        return await service.post_user_reward(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/community_users/')
async def post_community_users(raw_data: schemas.PostCommunityUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_community_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/question_master/id/')
async def delete_question_master_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_question_master_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/user_bucketlist/')
async def post_user_bucketlist(raw_data: schemas.PostUserBucketlist, db: Session = Depends(get_db)):
    try:
        return await service.post_user_bucketlist(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/question_master/id/')
async def put_question_master_id(raw_data: schemas.PutQuestionMasterId, db: Session = Depends(get_db)):
    try:
        return await service.put_question_master_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/communities/id/')
async def delete_communities_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_communities_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/reward/id/')
async def put_reward_id(raw_data: schemas.PutRewardId, db: Session = Depends(get_db)):
    try:
        return await service.put_reward_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/user_events/id/')
async def delete_user_events_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_user_events_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/communities/id/')
async def put_communities_id(raw_data: schemas.PutCommunitiesId, db: Session = Depends(get_db)):
    try:
        return await service.put_communities_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/post_comments/id/')
async def put_post_comments_id(raw_data: schemas.PutPostCommentsId, db: Session = Depends(get_db)):
    try:
        return await service.put_post_comments_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/posts_like/id/')
async def put_posts_like_id(raw_data: schemas.PutPostsLikeId, db: Session = Depends(get_db)):
    try:
        return await service.put_posts_like_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/venue/id/')
async def put_venue_id(raw_data: schemas.PutVenueId, db: Session = Depends(get_db)):
    try:
        return await service.put_venue_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/user_bucketlist/id/')
async def delete_user_bucketlist_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_user_bucketlist_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/user/user_id/')
async def delete_user_user_id(user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_user_user_id(db, user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

