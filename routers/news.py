from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_conf import get_db
from crud import news

# 创建 APIRouter 实例
router = APIRouter(prefix="/api/news", tags=["news"])

@router.get("/categories")
async def get_categories(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    categories = await news.get_categories(db, skip, limit)
    return {
        "code": 200,
        "message": "Hello categories",
        "data": categories
    }

@router.get("/list")
async def get_news_list(
  category_id: int = Query(..., alias="categoryId"),
  page: int = 0,
  page_size: int = Query(10, alias="pageSize", le=100),
  db: AsyncSession = Depends(get_db)
):
    news_list = await news.get_news_list(db, category_id, page, page_size)
    total = await news.get_news_count(db, category_id)
    has_more = total > page * page_size + len(news_list)
    return {
        "code": 200,
        "message": "获取新闻列表成功",
        "data": {
            "list": news_list,
            "total": total,
            "hasMore": has_more
        }
    }

# 获取新闻详情
@router.get("/detail")
async def get_news_details(id: int, db: AsyncSession = Depends(get_db)):
    news_detail = await news.get_news_detail(db, id)

    if not news_detail:
        return HTTPException(status_code=404, detail="新闻不存在")

    views_res = await news.increase_news_views(db, news_detail.id)

    if not views_res:
        return HTTPException(status_code=404, detail="新闻不存在")

    related_news = await news.find_related_news(db, news_detail.category_id, news_detail.id)

    # if not related_news:
    #     return HTTPException(status_code=404, detail="没有相关新闻")

    return {
        "code": 200,
        "message": "获取新闻详情成功",
        "data": {**news_detail.to_dict(), "relatedNews": related_news}
    }