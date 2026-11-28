import unittest
from collections import Counter

from create import analyze_lines, parse_line


class ParseLineTests(unittest.TestCase):
    def test_accepted_ssh_password(self):
        event = parse_line(
            "Nov 28 10:00:00 ubuntu sshd[123]: Accepted password for maycon from 192.0.2.10 port 55000 ssh2"
        )
        self.assertEqual(event.category, "SSH_SUCCESS")
        self.assertEqual(event.username, "maycon")
        self.assertEqual(event.ip, "192.0.2.10")

    def test_failed_ssh_invalid_user(self):
        event = parse_line(
            "Nov 28 10:01:00 ubuntu sshd[123]: Failed password for invalid user guest from 198.51.100.8 port 55001 ssh2"
        )
        self.assertEqual(event.category, "SSH_FAILURE")
        self.assertEqual(event.username, "guest")
        self.assertEqual(event.ip, "198.51.100.8")

    def test_unrelated_line_is_ignored(self):
        self.assertIsNone(parse_line("Nov 28 10:02:00 ubuntu systemd[1]: Started service."))


class AnalyzeLinesTests(unittest.TestCase):
    def test_repeated_failures_trigger_indicator(self):
        lines = [
            "Nov 28 10:00:00 ubuntu sshd[1]: Failed password for root from 203.0.113.7 port 5000 ssh2",
            "Nov 28 10:00:01 ubuntu sshd[1]: Failed password for root from 203.0.113.7 port 5001 ssh2",
            "Nov 28 10:00:02 ubuntu sshd[1]: Failed password for root from 203.0.113.7 port 5002 ssh2",
        ]
        events, successes, failures, alerts = analyze_lines(lines, threshold=3)
        self.assertEqual(len(events), 3)
        self.assertEqual(successes, Counter())
        self.assertEqual(failures["203.0.113.7"], 3)
        self.assertEqual(alerts, ["203.0.113.7"])

    def test_invalid_ip_is_not_counted(self):
        lines = [
            "Nov 28 10:00:00 ubuntu sshd[1]: Failed password for root from not-an-ip port 5000 ssh2"
        ]
        _events, _successes, failures, alerts = analyze_lines(lines)
        self.assertEqual(failures, Counter())
        self.assertEqual(alerts, [])


if __name__ == "__main__":
    unittest.main()
