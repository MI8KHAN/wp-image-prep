import unittest
from wp_image_prep import slug

class SlugTest(unittest.TestCase):
    def test_ascii(self):
        self.assertEqual(slug('My Photo 01.JPG'), 'my-photo-01')

    def test_accents_are_folded(self):
        self.assertEqual(slug('café-crème.png'), 'cafe-creme')

    def test_urdu_name_is_valid_and_not_empty(self):
        s = slug('تصویر.jpg')
        self.assertTrue(s)
        self.assertRegex(s, r'^[a-z0-9-]+$')

    def test_different_urdu_names_do_not_collide(self):
        self.assertNotEqual(slug('تصویر.jpg'), slug('دوسری.jpg'))

if __name__ == '__main__':
    unittest.main()
