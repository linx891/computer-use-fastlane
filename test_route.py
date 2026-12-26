import unittest
from route import Route


class Session(unittest.TestCase):
    def test_once(self):
        route = Route()
        for stage in ('attach', 'initialize'):
            route.begin(stage)
            with self.assertRaises(RuntimeError):
                route.begin(stage)
            route.finish('ok')
        self.assertEqual(route.stage, 'ready')
        with self.assertRaises(RuntimeError):
            route.begin('ready')

    def test_break(self):
        for result in ('timeout', 'disconnect', 'denied', 'unknown'):
            route = Route()
            route.begin('attach')
            route.finish(result)
            for stage in ('attach', 'initialize'):
                with self.assertRaises(RuntimeError):
                    route.begin(stage)
