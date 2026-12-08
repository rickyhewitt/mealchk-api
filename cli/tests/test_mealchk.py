import unittest
import mealchk


class TestMealchkAnalyze(unittest.TestCase):
    def test_returns_expected_dict_structure(self):
        result = mealchk.analyze("Ingredients water, salt")
        self.assertIsInstance(result, dict)
        self.assertIn("ingredients", result)
        self.assertIn("warnings", result)

    def test_clean_ingredients_return_no_warnings(self):
        result = mealchk.analyze(
            "Ingredients water, sea salt, olive oil, garlic, black pepper, tomato"
        )
        self.assertEqual(result["warnings"], [])

    def test_exact_matches(self):
        result = mealchk.analyze("Ingredients water, sugar, milk, salt")
        self.assertEqual(result["warnings"], ["sugar", "milk"])

    def test_mid_and_end_matches(self):
        result = mealchk.analyze(
            "Ingredients skimmed milk powder, whole milk, brown sugar"
        )
        self.assertEqual(
            result["warnings"],
            ["skimmed milk powder", "whole milk", "brown sugar"],
        )

    def test_index_zero_matches(self):
        """Regression test: prohibited words at the start of an ingredient."""
        result = mealchk.analyze(
            "Ingredients milk powder, wheat flour, sugar syrup, soy protein, corn flour"
        )
        self.assertEqual(
            result["warnings"],
            ["milk powder", "wheat flour", "sugar syrup", "soy protein", "corn flour"],
        )

    def test_commas_inside_parentheses_are_not_split(self):
        result = mealchk.analyze(
            "Ingredients Water, Stabilisers (Locust Bean Gum, Gellan Gum), Sea Salt."
        )
        self.assertEqual(
            result["ingredients"],
            ["water", "stabilisers (locust bean gum, gellan gum)", "sea salt"],
        )

    def test_duplicate_ingredients_are_removed(self):
        result = mealchk.analyze("Ingredients water, salt, water")
        self.assertEqual(result["ingredients"], ["water", "salt"])

    def test_sample_salmon_label(self):
        result = mealchk.analyze("Ingredients Salmon (Fish) (97%), Salt, Sugar.")
        self.assertEqual(
            result["ingredients"],
            ["salmon (fish) (97%)", "salt", "sugar"],
        )
        self.assertEqual(result["warnings"], ["sugar"])

    def test_sample_soup_label(self):
        raw = (
            "Vegetable and red lentil soup\n"
            "INGREDIENTS: Water, carrot (18%), potato (12%), onion (6%), "
            "swede (6%), turnip (6%), parsnip (4%), cauliflower (4%), celery (4%), "
            "red split lentils (1.5%), milk, single cream (milk), rapeseed oil, salt, "
            "parsley, white pepper."
        )
        result = mealchk.analyze(raw)
        self.assertEqual(result["warnings"], ["milk", "single cream (milk)"])


if __name__ == "__main__":
    unittest.main()
