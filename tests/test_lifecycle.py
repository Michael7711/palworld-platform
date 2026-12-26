import unittest

from examples.lifecycle import Server, may_park, should_restart, should_update


def server(wanted=True, running=True, players=0, memory=20.0):
    return Server(wanted, running, players, memory)


class Lifecycle(unittest.TestCase):
    def test_restarts_only_when_nearly_full_or_silent(self):
        self.assertFalse(should_restart(server()))
        self.assertTrue(should_restart(server(memory=85.0)))
        self.assertTrue(should_restart(server(players=None)))

    def test_never_restarts_under_a_player_or_on_a_guess(self):
        self.assertFalse(should_restart(server(players=1, memory=95.0)))
        self.assertFalse(should_restart(server(memory=None)))

    def test_updates_wait_for_an_empty_server(self):
        self.assertTrue(should_update(server(), newer_version=True))
        self.assertFalse(should_update(server(players=2), newer_version=True))
        self.assertFalse(should_update(server(), newer_version=False))

    def test_a_parked_server_stays_off(self):
        parked = server(wanted=False, running=False, players=None)
        self.assertFalse(should_update(parked, newer_version=True))
        self.assertFalse(should_restart(parked))

    def test_parking_needs_a_clear_answer(self):
        self.assertTrue(may_park(server()))
        self.assertFalse(may_park(server(players=1)))
        self.assertFalse(may_park(server(players=None)))
        self.assertTrue(may_park(server(running=False, players=None)))


if __name__ == "__main__":
    unittest.main()
