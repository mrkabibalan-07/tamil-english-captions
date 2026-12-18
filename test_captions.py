import unittest
from captions import convert, timestamp

class CaptionsTest(unittest.TestCase):
    def test_timestamp(self):
        self.assertEqual(timestamp(3661001), "01:01:01,001")
    def test_valid(self):
        srt, warnings = convert({"duration_ms": 3000, "cues": [
            {"start_ms": 0, "end_ms": 1000, "en": "Hello!"},
            {"start_ms": 1000, "end_ms": 2500, "en": "How are you?"}]})
        self.assertIn("00:00:01,000 --> 00:00:02,500", srt)
        self.assertEqual(warnings, [])
    def test_reject_overlap(self):
        with self.assertRaises(ValueError):
            convert({"duration_ms": 3000, "cues": [
                {"start_ms": 0, "end_ms": 1000, "en": "Hello"},
                {"start_ms": 900, "end_ms": 2000, "en": "Again"}]})
    def test_reject_out_of_bounds(self):
        with self.assertRaises(ValueError):
            convert({"duration_ms": 1000, "cues": [
                {"start_ms": 0, "end_ms": 2000, "en": "Hello"}]})
    def test_warn_reading_speed(self):
        _, warnings = convert({"duration_ms": 1000, "cues": [
            {"start_ms": 0, "end_ms": 1000, "en": "A long sentence for a short cue."}]})
        self.assertTrue(any("reading speed" in w for w in warnings))

if __name__ == "__main__":
    unittest.main()
