import unittest
from bench import fixture, trial, isolated, launch, sync_playwright, summary


class Browser(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = sync_playwright().start()
        cls.browser = launch(cls.p)
        cls.page = isolated(cls.browser)

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.p.stop()

    def test_faults_stop(self):
        for mode in ('baseline', 'optimized'):
            for fault in ('modal','duplicate','changed','blocked','focus','corrupt'):
                with self.subTest(mode=mode, fault=fault):
                    fixture(self.page, 0, fault)
                    row = trial(self.page, mode)
                    self.assertFalse(row['ok'])
                    self.assertEqual(row['actions'], 1)
                    self.assertEqual(self.page.locator('input').nth(1).input_value(), '')

    def test_receipt(self):
        for mode, count in [('baseline',3), ('optimized',1)]:
            fixture(self.page, 5)
            row = trial(self.page, mode)
            self.assertTrue(row['ok'], row)
            self.assertEqual(row['actions'], 3)
            self.assertEqual(row['observations'], count)
            self.assertEqual(row['batches'], count)
            self.assertEqual(summary([row, {'ok':False}])['rate'], .5)
