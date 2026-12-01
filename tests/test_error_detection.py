"""Birim testleri - Hata tespiti ve egzersiz onerisi."""
import sys
import os
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.detect_error_label import (
    detect_error_label,
    normalize_text,
    levenshtein_distance,
    word_error_labels,
    simplify_label,
    FINAL_LABELS,
)
from scripts.exercise_recommender import recommend_exercise, FINAL_LABELS as EXERCISE_LABELS


class TestNormalizeText(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(normalize_text("  Hello  World  "), "hello world")

    def test_punctuation(self):
        self.assertEqual(normalize_text("Hello, World!"), "hello world")

    def test_empty(self):
        self.assertEqual(normalize_text(""), "")

    def test_none(self):
        self.assertEqual(normalize_text(None), "")


class TestLevenshteinDistance(unittest.TestCase):
    def test_identical(self):
        self.assertEqual(levenshtein_distance("abc", "abc"), 0)

    def test_one_substitution(self):
        self.assertEqual(levenshtein_distance("abc", "axc"), 1)

    def test_one_deletion(self):
        self.assertEqual(levenshtein_distance("abc", "ab"), 1)

    def test_one_insertion(self):
        self.assertEqual(levenshtein_distance("ab", "abc"), 1)

    def test_empty(self):
        self.assertEqual(levenshtein_distance("", "abc"), 3)
        self.assertEqual(levenshtein_distance("abc", ""), 3)


class TestWordErrorLabels(unittest.TestCase):
    def test_identical(self):
        self.assertEqual(word_error_labels("kitap", "kitap"), [])

    def test_harf_atlama(self):
        labels = word_error_labels("kitap", "ktap")
        self.assertIn("harf_atlama", labels)

    def test_harf_ekleme(self):
        labels = word_error_labels("kitap", "kitaap")
        self.assertIn("harf_ekleme", labels)

    def test_harf_degistirme(self):
        labels = word_error_labels("kitap", "kotap")
        self.assertIn("harf_degistirme", labels)

    def test_harf_yer_degistirme(self):
        labels = word_error_labels("kalem", "kaelm")
        self.assertIn("harf_yer_degistirme", labels)


class TestDetectErrorLabel(unittest.TestCase):
    def test_correct_reading(self):
        self.assertEqual(detect_error_label("kitap", "kitap"), "okuma_dogru")

    def test_harf_atlama(self):
        result = detect_error_label("kitaplar", "kitaplar".replace("a", "", 1))
        self.assertIn(result, FINAL_LABELS)

    def test_returns_valid_label(self):
        result = detect_error_label("merhaba dunya", "merhaba dunya")
        self.assertIn(result, FINAL_LABELS)

    def test_empty_inputs(self):
        result = detect_error_label("", "")
        self.assertIn(result, FINAL_LABELS)

    def test_none_inputs(self):
        result = detect_error_label(None, None)
        self.assertIn(result, FINAL_LABELS)

    def test_output_is_simplified(self):
        # Sonuc her zaman FINAL_LABELS icinde olmali
        test_cases = [
            ("kitap", "kitap"),
            ("kitap", "ktap"),
            ("merhaba", "merhaba"),
            ("defter", "tefter"),
            ("kalem", "kamle"),
        ]
        for correct, stt in test_cases:
            result = detect_error_label(correct, stt)
            self.assertIn(result, FINAL_LABELS,
                          f"'{correct}' vs '{stt}' -> '{result}' not in FINAL_LABELS")


class TestExerciseRecommender(unittest.TestCase):
    def test_valid_label(self):
        result = recommend_exercise("harf_atlama")
        self.assertEqual(result["error_label"], "harf_atlama")
        self.assertIn("exercise_title", result)
        self.assertIn("explanation", result)
        self.assertIn("instruction", result)
        self.assertIn("example", result)

    def test_invalid_label_defaults_to_belirsiz(self):
        result = recommend_exercise("invalid_label")
        self.assertEqual(result["error_label"], "belirsiz")

    def test_all_labels_have_exercises(self):
        for label in EXERCISE_LABELS:
            result = recommend_exercise(label)
            self.assertEqual(result["error_label"], label)
            self.assertTrue(len(result["exercise_title"]) > 0)

    def test_empty_label(self):
        result = recommend_exercise("")
        self.assertEqual(result["error_label"], "belirsiz")

    def test_none_label(self):
        result = recommend_exercise(None)
        self.assertEqual(result["error_label"], "belirsiz")


class TestSimplifyLabel(unittest.TestCase):
    def test_known_mapping(self):
        self.assertEqual(simplify_label("hece_atlama"), "harf_atlama")
        self.assertEqual(simplify_label("hece_ekleme"), "harf_ekleme")
        self.assertEqual(simplify_label("sert_yumusak_ses"), "harf_degistirme")

    def test_unknown_label(self):
        self.assertEqual(simplify_label("unknown_label"), "belirsiz")

    def test_final_label_passthrough(self):
        self.assertEqual(simplify_label("okuma_dogru"), "okuma_dogru")


if __name__ == "__main__":
    unittest.main()