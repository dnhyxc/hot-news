from sqlalchemy import func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from models.news import Category, News

# 获取新闻分类
async def get_categories(db: AsyncSession, skip: int = 0, limit: int = 100):
	stmt = select(Category).offset(skip).limit(limit)
	result = await db.execute(stmt)
	return result.scalars().all()

# 获取新闻列表
async def get_news_list(db: AsyncSession, category_id: int, page: int = 0, page_size: int = 10):
	stmt = select(News).where(News.category_id == category_id).offset(page * page_size).limit(page_size)
	result = await db.execute(stmt)
	return result.scalars().all()

# 获取新闻数量
async def get_news_count(db: AsyncSession, category_id: int):
	stmt = select(func.count(News.id)).where(News.category_id == category_id)
	result = await db.execute(stmt)
	return result.scalar_one() # 只能有一个结果，否则报错

# 获取新闻详情
async def get_news_detail(db: AsyncSession, news_id: int):
	stmt = select(News).where(News.id == news_id)
	result = await db.execute(stmt)
	return result.scalar_one_or_none()

# 增加浏览量
async def increase_news_views(db: AsyncSession, news_id: int):
	stmt = update(News).where(News.id == news_id).values(views=News.views + 1)
	result = await db.execute(stmt)
	# 更新后立即提交到数据库
	await db.commit()
	# 更新 -> 需要检查数据库是否真正命中了这条数据 -> 命中了就返回 True
	return result.rowcount > 0

# 查找相关新闻
async def find_related_news(db: AsyncSession, news_id: int, category_id: int, limit: int = 5):
		# order_by -> 排序 -> 按照浏览量和发布时间降序排序
		stmt = select(News).where(News.id != news_id, News.category_id == category_id).order_by(News.views.desc(), News.publish_time.desc()).limit(limit)
		result = await db.execute(stmt)
		# return result.scalars().all()
		related_news = result.scalars().all()
		return [{
			"id": news_detail.id,
			"title": news_detail.title,
			"content": news_detail.content,
			"views": news_detail.views,
			"publishTime": news_detail.publish_time,
			"image": news_detail.image,
			"author": news_detail.author,
			"categoryId": news_detail.category_id
		} for news_detail in related_news]