import unittest

from wp_image_prep import slug


class SlugTests(unittest.TestCase):
    def test_urdu_name_has_a_stable_ascii_fallback(self):
        name = slug("میری تصویر.jpg")
        self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
        self.assertEqual(name, slug("میری تصویر.jpg"))
        self.assertNotEqual(name, slug("دوسری تصویر.jpg"))

    def test_keep_readable_ascii_words(self):
        self.assertEqual(slug("Summer تصویر 2026.JPG"), "summer-2026")
