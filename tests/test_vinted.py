import unittest
from pathlib import Path

from hoarder.sources.vinted import Vinted

FIX = Path(__file__).parent / "fixtures"


class VintedCatalogTest(unittest.TestCase):
    def test_catalog_2026_12_markup(self):
        # Summary in a nested <div title> / image alt, lowercase "marque:" / "état:" labels.
        items = list(Vinted.parse_catalog((FIX / "vinted_catalog_2026-12.html").read_text()))
        self.assertEqual([i["source_id"] for i in items], ["11182620119", "11180992378"])
        risser = items[0]
        self.assertEqual(risser["url"], "https://www.vinted.fr/items/11182620119-foot-2026-2027-extra-sticker-risser-rc-lens")
        self.assertEqual(risser["title"], "Foot 2026-2027 extra sticker Risser RC Lens")
        self.assertEqual((risser["brand"], risser["condition"]), ("Panini", "Très bon état"))
        self.assertEqual((risser["price"], risser["price_total"]), (15.0, 16.45))
        self.assertTrue(risser["image"].startswith("https://images1.vinted.net/"))

    def test_legacy_anchor_title_markup(self):
        page = ('<div data-testid="product-item-id-42"><img src="https://images1.vinted.net/t/x.webp"/>'
                '<a href="/items/42-udol-rc-lens?referrer=catalog" title="Udol RC Lens /10, Marque: Panini, '
                'État: Neuf, 1 200,00 €, 1 260,75 €"></a></div>')
        (item,) = Vinted.parse_catalog(page)
        self.assertEqual((item["title"], item["brand"], item["condition"]), ("Udol RC Lens /10", "Panini", "Neuf"))
        self.assertEqual((item["price"], item["price_total"]), (1200.0, 1260.75))


if __name__ == "__main__":
    unittest.main()
