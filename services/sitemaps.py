"""
Django Sitemap Configuration for PROS Construction
Add 'django.contrib.sitemaps' to INSTALLED_APPS in settings.py
"""
from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticViewSitemap(Sitemap):
    """Sitemap for static pages"""
    priority = 0.8
    changefreq = 'monthly'
    protocol = 'https'

    def items(self):
        return ['index', 'about', 'contact', 'gallery']

    def location(self, item):
        return reverse(item)


# Priority overrides for specific pages
class HomeSitemap(Sitemap):
    """Homepage gets highest priority"""
    priority = 1.0
    changefreq = 'weekly'
    protocol = 'https'

    def items(self):
        return ['index']

    def location(self, item):
        return reverse(item)


class ServicesSitemap(Sitemap):
    """Services pages sitemap"""
    priority = 0.9
    changefreq = 'monthly'
    protocol = 'https'

    def items(self):
        return ['services']

    def location(self, item):
        return reverse(item)


# Dictionary to pass to urls.py
sitemaps = {
    'home': HomeSitemap,
    'services': ServicesSitemap,
    'static': StaticViewSitemap,
}
