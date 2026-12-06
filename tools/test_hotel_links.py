"""Named hotels in the body become disclosed Stay22 links (Yuki, 6 December 2026), without a build."""
import importlib.util
import sys
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlparse
import re

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'site'))
SPEC = importlib.util.spec_from_file_location('latamvela_hotel_links', ROOT / 'site/generate.py')
generate = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(generate)

GUIDE = {'slug': 'where-to-stay-x', 'hotelBases': [
    {'name': 'Town · Centro', 'address': 'Centro, Town', 'hotels': [
        {'name': 'Casa A', 'address': '1 Main St, Town', 'band': 'budget'},
        {'name': 'Casa A & B Suites', 'address': '2 Main St, Town', 'band': 'mid'}]},
    {'name': 'Official', 'address': 'x', 'officialBookingUrl': 'https://example.org/'},
    {'name': 'Hotel C, Port', 'hotelName': 'Hotel C', 'address': '3 Pier Rd, Port', 'hotel': True}]}


def hrefs(html):
    return re.findall(r'<a class="hotel-link" href="([^"]+)"[^>]*>([^<]+)', html)


class HotelLinks(unittest.TestCase):
    def setUp(self):
        self.hotels = generate.named_hotels(GUIDE)

    def test_named_hotels_indexes_match_the_stay_box(self):
        self.assertEqual([(h['name'], i) for h, i, _ in self.hotels],
                         [('Casa A', 0), ('Casa A & B Suites', 1), ('Hotel C, Port', 1)])

    def test_first_mention_only_longest_name_first(self):
        linked = set()
        html = generate.link_hotel_names('<p>Casa A &amp; B Suites and Casa A.</p>', 'de', 'mexico', GUIDE, self.hotels, linked)
        html += generate.link_hotel_names('<p>Casa A again.</p>', 'de', 'mexico', GUIDE, self.hotels, linked)
        links = hrefs(html)
        self.assertEqual([t for _, t in links], ['Casa A &amp; B Suites', 'Casa A'])
        q = parse_qs(urlparse(links[1][0].replace('&amp;', '&')).query)
        self.assertEqual(q['hotelname'], ['Casa A'])
        self.assertEqual(q['campaign'], ['de_mexico_where_to_stay_x_hotel_0_inline'])
        self.assertIn('rel="sponsored noopener"', html)

    def test_hotel_name_not_display_name_and_no_link_inside_link(self):
        html = generate.link_hotel_names('<p><a href="/en/x/">Hotel C</a> then Hotel C.</p>', 'en', 'mexico', GUIDE, self.hotels, set())
        self.assertTrue(html.startswith('<p><a href="/en/x/">Hotel C</a> then <a class="hotel-link"'))

    def test_itinerary_stop_keeps_its_nights(self):
        guide = {'slug': 'x-7-days', 'hotelBases': [{'name': 'Hotel D', 'address': '4 Main St, Town', 'hotel': True, 'nights': 3}]}
        html = generate.link_hotel_names('<p>Hotel D.</p>', 'en', 'mexico', guide, generate.named_hotels(guide), set())
        self.assertIn('<a data-stay-nights="3" class="hotel-link"', html)
        picked = generate.named_hotels(guide) + [({'name': 'Hotel D', 'address': '4 Main St, Town', 'band': 'mid'}, 101, None)]
        html = generate.link_hotel_names('<p>Hotel D.</p>', 'en', 'mexico', guide, picked, set())
        self.assertIn('data-stay-nights="3"', html)

    def test_finnish_and_hungarian_case_endings(self):
        for lang, word in (('fi', 'Casa Assa'), ('hu', 'Casa Aban')):
            html = generate.link_hotel_names(f'<p>{word}.</p>', lang, 'mexico', GUIDE, self.hotels, set())
            self.assertEqual([t for _, t in hrefs(html)], ['Casa A'], lang)
            self.assertIn('</a>' + word[6:] + '.', html)

    def test_word_boundaries(self):
        html = generate.link_hotel_names('<p>Casa Abierta is not Casa A.</p>', 'en', 'mexico', GUIDE, self.hotels, set())
        self.assertEqual([t for _, t in hrefs(html)], ['Casa A'])
        self.assertIn('<p>Casa Abierta is not <a', html)


class StayPicks(unittest.TestCase):
    def test_every_entry_names_a_destination_and_districts_with_hotels(self):
        import json
        for key, v in generate.STAY_PICKS.items():
            country, slug = key.split('/')
            dest = json.loads((ROOT / 'content' / country / 'en' / f'{slug}.json').read_text())
            self.assertEqual(dest.get('kind', 'destination'), 'destination', key)
            if 'hotels' in v:   # hotels picked for the destination's own district: name, street address, source, check date
                self.assertLess(v['base'], len(dest['hotelBases']), key)
                self.assertRegex(v['checkedOn'], r'^\d{4}-\d{2}-\d{2}$', key)
                for h in v['hotels']:
                    self.assertTrue(h['name'] and h['address'] and h['source'].startswith('https://'), key)
                    self.assertIn(h.get('band', 'budget'), generate.HOTEL_BANDS, key)
                continue
            gc, gs = v['guide'].split('/') if '/' in v['guide'] else (country, v['guide'])
            self.assertTrue(gs.startswith('where-to-stay') or gs.endswith('-trip-cost'), key)
            stay = json.loads((ROOT / 'content' / gc / 'en' / f'{gs}.json').read_text())
            names = {b['name'] for b in stay['hotelBases'] if b.get('hotels') and not b.get('officialBookingUrl')}
            self.assertTrue(1 <= len(v['bases']) <= 2, key)
            for b in v['bases']:
                self.assertIn(b, names, key)


if __name__ == '__main__':
    unittest.main()
