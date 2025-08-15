from django.test import TestCase

from menu.templatetags.menu_tags import is_active_url, get_absolute_url


class MenuItemModelTests(TestCase):
    def test_url_check(self):
        self.assertEqual(get_absolute_url("website:about"), "/about/")