import hashlib
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch
from PIL import Image
import generate


class PortraitTests(unittest.TestCase):
    def test_original_photo_is_unchanged(self):
        self.assertEqual(hashlib.sha256(generate.PHOTO.read_bytes()).hexdigest(), generate.PHOTO_SHA256)

    def test_cell_geometry_preserves_square_portrait(self):
        ratio = generate.ASCII_WIDTH * generate.CELL_WIDTH / (generate.ASCII_HEIGHT * generate.CELL_HEIGHT)
        self.assertLess(abs(ratio - 1), 0.02)
        for dark in (True, False):
            lines = generate.image_to_ascii(dark)
            self.assertEqual(len(lines), generate.ASCII_HEIGHT)
            self.assertTrue(all(len(line) == generate.ASCII_WIDTH for line in lines))
            self.assertGreater(len(set(''.join(lines))), 5)

    def test_theme_polarity_preserves_photograph_luminance(self):
        with tempfile.TemporaryDirectory() as temporary:
            photo = Path(temporary) / 'fixture.png'
            for brightness, dark_char, light_char in [(0, ' ', '@'), (255, '@', ' ')]:
                Image.new('L', (100, 100), brightness).save(photo)
                with patch.object(generate, 'PHOTO', photo):
                    self.assertEqual(set(''.join(generate.image_to_ascii(True))), {dark_char})
                    self.assertEqual(set(''.join(generate.image_to_ascii(False))), {light_char})

    def test_svg_is_self_contained_and_deterministic(self):
        namespace = '{http://www.w3.org/2000/svg}'
        for dark in (False, True):
            for mobile in (False, True):
                name = ('dark' if dark else 'light') + ('_mobile.svg' if mobile else '_mode.svg')
                svg = generate.make_svg(dark, mobile)
                self.assertEqual((generate.ROOT / name).read_text(), svg)
                root = ET.fromstring(svg)
                self.assertEqual(root.attrib['viewBox'], '0 0 600 980' if mobile else '0 0 1200 720')
                self.assertIsNotNone(root.find(namespace + 'title'))
                self.assertIsNotNone(root.find(namespace + 'desc'))
                self.assertEqual(len([node for node in root if node.get('textLength')]), generate.ASCII_HEIGHT)
                self.assertNotIn('<script', svg)
                self.assertNotIn('href="http', svg)
                self.assertIn('href="data:image/jpeg;base64,', svg)
                self.assertNotIn('PUBLIC REPOSITORIES', svg)
                self.assertNotIn('FOLLOWERS', svg)

    def test_readme_uses_real_clickable_brand_and_public_project_links(self):
        source = (generate.ROOT / 'README.md').read_text()
        for brand in ['elektroniker', 'trading', 'ai', 'evangelist', 'politics']:
            self.assertIn('https://hephzibahbehulah.com/brands/' + brand, source)
        for image in ['dark_mobile.svg', 'light_mobile.svg', 'dark_mode.svg', 'light_mode.svg']:
            self.assertIn('./' + image, source)
        for forbidden in ['github-readme-stats', 'skillicons.dev', 'mailto:', 'Hamburg, Germany', 'github.com/HephzibahBehulah/Water-Pump', 'raw.githubusercontent.com']:
            self.assertNotIn(forbidden, source)

    def test_public_profile_preserves_qualification_and_privacy_boundaries(self):
        source = (generate.ROOT / 'README.md').read_text()
        self.assertIn('Cybersecurity studies', source)
        self.assertIn('Feb 2025 – Feb 2026', source)
        self.assertIn('research proposal', source)
        self.assertNotIn('programme paused', source.lower())
        self.assertIn('August 2022', source)
        self.assertIn('electrical installation and maintenance', source)
        self.assertNotIn('/de/das-team/', source)
        for private in ['@gmail.com', 'Shanghaiallee', 'Profile.pdf', 'sediment://', 'attachment_id']:
            self.assertNotIn(private, source)
        self.assertEqual(hashlib.sha256((generate.ROOT / 'assets/hb-official.jpg').read_bytes()).hexdigest(),
                         '409c401be5189b80593797cbaf00a3a42a91ab8c0645e3648ff91205b47d4c95')

    def test_generator_needs_no_network_or_token(self):
        source = (generate.ROOT / 'generate.py').read_text()
        for forbidden in ['urllib', 'requests.', 'GITHUB_TOKEN', 'get_github_stats']:
            self.assertNotIn(forbidden, source)


if __name__ == '__main__':
    unittest.main()
