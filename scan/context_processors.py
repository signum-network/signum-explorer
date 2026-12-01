from django.conf import settings

from scan.caching_data.exchange import CachingExchangeData


def settings_context_processor(request):
    return {
        "google_tracking_id": settings.GOOGLE_TRACKING_ID,
        "ipfs_gateway": settings.IPFS_GATEWAY,
        "ad_banner_enabled": settings.AD_BANNER_ENABLED,
        "ad_banner_link": settings.AD_BANNER_LINK,
        "ad_banner_ipfs_image": settings.AD_BANNER_IPFS_IMAGE,
        "test_net": settings.TEST_NET,
        "wallet_url": settings.WALLET_URL,
        "burst_info": {"exchange": CachingExchangeData().cached_data},
    }
