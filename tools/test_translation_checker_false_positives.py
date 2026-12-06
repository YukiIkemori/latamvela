"""Regressions: street numbers, "no 1,200", and weekday dates must not be misread by the checker."""
from collections import Counter
import unittest
import translation_check as checker
from translation_dates import date_tokens


class CheckerFalsePositiveTests(unittest.TestCase):
    def test_street_number_before_distance(self):
        self.assertEqual(checker.nums('Rua Coropés 88, 800 m from Faria Lima station'), Counter({88: 1, 800: 1}))
        self.assertEqual(checker.nums('Calle 14, Avenida 8, 300 m south of the park'),
                         Counter({14: 1, 8: 1, 300: 1}))

    def test_money_and_real_grouping_unchanged(self):
        self.assertEqual(checker.nums('about US$ 1,200 a night'), Counter({1200: 1}))
        self.assertEqual(checker.nums('a climb of 1,200 m'), Counter({1200: 1}))

    def test_lowercase_no_is_a_word_not_an_abbreviation(self):
        self.assertEqual(checker.nums('below 3,000 m, no 1,200 to 3,500 m in a day'),
                         Counter({3000: 1, 1200: 1, 3500: 1}))
        self.assertEqual(checker.nums('Monument No. 473, 10,000 pines'), Counter({473: 1, 10000: 1}))

    def test_weekday_date_after_a_comma_does_not_roll_over_the_year(self):
        en = 'fares for every date (2 January to 25 April 2027, Tuesday 2 March among them)'
        self.assertNotIn((2028, 3, 2), date_tokens('en', en))

    def test_full_sentences_pass(self):
        en = 'Free entry; Rua Coropés 88, 800 m from Faria Lima station.'
        de = 'Freier Eintritt; Rua Coropés 88, 800 m von der Station Faria Lima.'
        errs, _ = checker.text_checks('de', en, de)
        self.assertEqual(errs, [])
        en = 'One-way fares of US$80 (2 January to 25 April 2027, Tuesday 2 March among them).'
        de = 'Einfache Flüge für US$80 (vom 2. Januar bis 25. April 2027, darunter Dienstag, 2. März).'
        errs, _ = checker.text_checks('de', en, de)
        self.assertEqual(errs, [])


class MoreFalsePositiveTests(unittest.TestCase):
    def ok(self, lang, en, tr):
        errs, _ = checker.text_checks(lang, en, tr)
        self.assertEqual(errs, [], (en, tr))

    def test_route_and_km_numbers(self):
        self.ok('da', 'From Bariloche by Route 40, 1,392 km to El Chaltén.', 'Fra Bariloche ad rute 40, 1.392 km til El Chaltén.')
        self.ok('da', 'viewpoint at km 40, 945 m, over the lake', 'udsigtspunkt ved km 40, i 945 m højde, over søen')
        self.ok('pl', 'Puerto Varas is on Route 5, 1,050 km from Santiago.', 'Puerto Varas leży przy Route 5, 1050 km od Santiago.')

    def test_street_list_before_distance(self):
        self.ok('de', 'on Avenida 3 bis between Calles 28 and 30, 300 m north of Paseo Colón',
                'an der Avenida 3 bis zwischen den Calles 28 und 30, 300 m nördlich der Paseo Colón')

    def test_age_limit_before_next_price(self):
        self.ok('de', 'tourist class ARS 80,000 over 13, ARS 40,000 ages 4-12; premium ARS 250,000',
                'Touristenklasse ARS 80.000 über 13, ARS 40.000 für 4 bis 12 Jahre; Premium ARS 250.000')
        self.ok('it', 'foreign adult CLP 8,200, 13-17 CLP 4,500, 0-12 free',
                'adulto straniero CLP 8.200, 13-17 anni CLP 4.500, 0-12 anni gratis')

    def test_route_number_then_and_price(self):
        self.ok('pl', 'costs ₡6,160 to Manuel Antonio by Route 27, and ₡4,750 to Quepos',
                'kosztuje ₡6160 do Manuel Antonio drogą Ruta 27, a do Quepos ₡4750')

    def test_fraction_hours_after_a_price(self):
        self.ok('it', 'De La Gente (USD 45, 3½ to 4 hours) for a grower', 'De La Gente (USD 45, da 3½ a 4 ore) per un coltivatore')

    def test_an_hour_and_qr_ticket(self):
        self.ok('it', 'fares about MXN 700–800 an hour for the boat', "tariffe di circa MXN 700–800 l'ora per la barca")
        self.ok('pt', 'on one R$5.40 QR ticket', 'com um bilhete QR de R$5,40')

    def test_mixed_decimal_separators(self):
        self.assertEqual(checker.nums('EUR 1,756.062 pesos'), checker.nums('EUR 1 756,062 pesos', lang='pl'))

    def test_italian_ottocento_is_the_19th_century(self):
        self.ok('it', '19th-century European immigrant architecture', "Architettura degli immigrati europei dell'Ottocento")

    def test_figure_space_grouping(self):
        self.assertEqual(checker.nums('1\u2007392 km'), Counter({1392: 1}))

    def test_bis_zu_range_and_polish_line_price(self):
        self.ok('de', 'fares about MXN 700–800 an hour for the boat', 'Tarife von etwa MXN 700 bis zu 800 pro Stunde für das Boot')
        self.ok('pl', 'BOB 3 first line, BOB 2 transfer', 'pierwsza linia 3 BOB, przesiadka 2 BOB')
        self.ok('pl', 'about US$950 on a budget and US$2,050 in comfort', 'około 950 USD w wersji budżetowej i 2050 USD w komfortowej')

    def test_day_number_year_after_from_and_addresses(self):
        self.ok('pt', 'the same back on day 4, and MXN 6 for a taxi', 'o mesmo no dia 4, e MXN 6 de táxi')
        self.ok('pl', 'S/163 from 2027 and S/152 in 2026', 'S/163 od 2027 i S/152 w 2026')

    def test_round3(self):
        self.ok('pl', 'half-day trip ARS 47,400, full day ARS 52,000', 'wycieczka na pół dnia 47 400 ARS, cały dzień 52 000 ARS')
        self.ok('it', 'crema del día CLP 10,000; pisco sour CLP 7,000', 'crema del día 10.000 CLP; pisco sour 7.000 CLP')
        self.ok('no', 'ARS 47,400 in 2026, ARS 52,000 from January 2027', 'ARS 47 400 i 2026, ARS 52 000 fra januar 2027')
        self.ok('it', 'USD 37 by car for up to 3 and USD 45 by van for up to 6', 'USD 37 in auto per un massimo di 3 persone e USD 45 in furgone per un massimo di 6 persone')
        self.ok('it', 'from USD 35, 4½ to 6½ hours', 'da USD 35, 4½ - 6½ ore')

    def test_round4(self):
        self.ok('es', 'Los 36 Billares, Avenida de Mayo 1265, ARS 7,800', 'Los 36 Billares, Avenida de Mayo 1265, ARS 7.800')
        self.ok('fr', 'cheapest 3-star found $45, 4-star from $1,156', 'hôtel 3 étoiles le moins cher trouvé 45 $, 4 étoiles à partir de 1 156 $')
        self.ok('hu', 'about 1 h 15, USD 40 by taxi', 'körülbelül 1 óra 15 perc, USD 40 taxival')
        self.ok('fr', 'January averages 30.1°C and June 16°C', 'en janvier, la maximale moyenne est de 30,1 °C, et en juin 16 °C')

    def test_round4b(self):
        self.ok('hu', 'consular fee of USD or EUR 150 and interview', '150 USD vagy 150 EUR konzuli illeték és interjú')
        self.ok('hu', 'Day 9, Thursday 17 December, is the castle day', 'a vár napja a 9. nap, csütörtök, december 17.')
        self.ok('hu', 'Table 226-26, 2 December 2026: rate', 'Táblázat 226-26, 2026. december 2.: árfolyam')

    def test_dates(self):
        self.ok('da', 'BOB 12.09 for 5 to 7 December. Until April 2026 it was held.',
                'BOB 12,09 fra den 5. december til den 7. december. Indtil april 2026 blev den holdt.')
        self.ok('da', 'Date in 2027 | Saturday 6 to Tuesday 9 February | Carnival', 'Dato i 2027 | Lørdag den 6. til tirsdag den 9. februar | Karneval')
        self.ok('it', 'January averages 30.1°C and June 16°C, and rain', 'a gennaio 30,1°C e a giugno 16°C, e piove')


if __name__ == '__main__':
    unittest.main()
