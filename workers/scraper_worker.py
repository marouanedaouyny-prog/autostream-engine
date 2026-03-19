from workers.celery import celery_app


@celery_app.task(name="workers.scraper_worker.scrape_tiktok_trending")
def scrape_tiktok_trending():
    from app.services.scraper.tiktok import TikTokScraper

    scraper = TikTokScraper()
    return {"status": "completed", "platform": "tiktok"}


@celery_app.task(name="workers.scraper_worker.scrape_instagram_trending")
def scrape_instagram_trending():
    from app.services.scraper.instagram import InstagramScraper

    scraper = InstagramScraper()
    return {"status": "completed", "platform": "instagram"}


@celery_app.task(name="workers.scraper_worker.scrape_youtube_trending")
def scrape_youtube_trending():
    from app.services.scraper.youtube import YouTubeScraper

    scraper = YouTubeScraper()
    return {"status": "completed", "platform": "youtube"}
