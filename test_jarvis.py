import unittest
from unittest.mock import patch, MagicMock
import math
import os
import jarvis

class TestJarvisDiagnostics(unittest.TestCase):
    def test_get_system_status(self):
        status = jarvis.JarvisDiagnostics.get_system_status()
        self.assertIn("os", status)
        self.assertIn("cpu_count", status)
        self.assertIn("ram_total_gb", status)
        self.assertIn("disk_total_gb", status)
        self.assertGreaterEqual(status["cpu_count"], 1)

class TestJarvisNetwork(unittest.TestCase):
    @patch('requests.get')
    def test_get_public_ip_info_success(self, mock_get):
        # Mock successful JSON response from ip-api.com
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "status": "success",
            "query": "1.2.3.4",
            "city": "Austin",
            "regionName": "Texas",
            "country": "United States",
            "isp": "Starknet Wireless",
            "timezone": "America/Chicago"
        }
        mock_get.return_value = mock_response

        ip_info = jarvis.JarvisNetwork.get_public_ip_info()
        self.assertEqual(ip_info["ip"], "1.2.3.4")
        self.assertEqual(ip_info["city"], "Austin")
        self.assertEqual(ip_info["country"], "United States")

    @patch('requests.get')
    def test_get_public_ip_info_fallback(self, mock_get):
        # Force requests.get to throw an exception
        mock_get.side_effect = Exception("Connection Refused")

        ip_info = jarvis.JarvisNetwork.get_public_ip_info()
        # Fallback details should still be returned
        self.assertEqual(ip_info["ip"], "127.0.0.1 (Offline mode)")
        self.assertEqual(ip_info["city"], "Malibu")

    @patch('requests.get')
    def test_get_weather_success(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "current_condition": [{
                "temp_C": "25",
                "weatherDesc": [{"value": "Partly Cloudy"}],
                "humidity": "60",
                "windspeedKmph": "15"
            }]
        }
        mock_get.return_value = mock_response

        weather = jarvis.JarvisNetwork.get_weather("Malibu")
        self.assertEqual(weather["location"], "Malibu")
        self.assertEqual(weather["temperature"], "25°C")
        self.assertEqual(weather["description"], "Partly Cloudy")

    @patch('requests.get')
    def test_get_weather_fallback(self, mock_get):
        mock_get.side_effect = Exception("API rate limited")

        weather = jarvis.JarvisNetwork.get_weather("New York")
        # Assert fallback is populated
        self.assertIn("New York", weather["location"])
        self.assertIn("Simulated", weather["location"])
        self.assertTrue(weather["temperature"].endswith("°C"))

class TestJarvisMathEngine(unittest.TestCase):
    def test_basic_evaluations(self):
        res1 = jarvis.JarvisMathEngine.evaluate("2 + 2")
        self.assertIn("4", res1)

        res2 = jarvis.JarvisMathEngine.evaluate("sqrt(144)")
        self.assertIn("12", res2)

        res3 = jarvis.JarvisMathEngine.evaluate("pi")
        self.assertIn(str(math.pi), res3)

    def test_invalid_characters_and_commands(self):
        # We block non-mathematical words/builtins for security reasons
        res = jarvis.JarvisMathEngine.evaluate("import os; os.system('ls')")
        self.assertIn("Error", res)

class TestJarvisAssistant(unittest.TestCase):
    def setUp(self):
        self.assistant = jarvis.JarvisAssistant()

    def test_initial_state(self):
        self.assertEqual(self.assistant.personality_key, "loyal")
        self.assertEqual(self.assistant.power_level, 100.0)
        self.assertFalse(self.assistant.house_party_active)

    def test_personality_switching(self):
        # Valid switch
        msg = self.assistant.set_personality("sarcastic")
        self.assertIn("Sarcastic Jarvis", msg)
        self.assertEqual(self.assistant.personality_key, "sarcastic")

        # Invalid switch
        msg2 = self.assistant.set_personality("bad_personality_mode")
        self.assertIn("Unknown personality", msg2)
        # Should stay at previous valid personality
        self.assertEqual(self.assistant.personality_key, "sarcastic")

    def test_hud_header(self):
        panel = self.assistant.get_hud_header()
        self.assertIsNotNone(panel)
        self.assertIn("STARK INDUSTRIES SECURE MAINFRAME", panel.title)

if __name__ == "__main__":
    unittest.main()
