import unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'computer-use-fastlane'/'scripts'))
sys.path.insert(0,str(Path(__file__).parent))
from policy import next_observation, simulate
class PolicyTests(unittest.TestCase):
    def test_stable_unique(self):
        self.assertEqual(next_observation('stable', True), 'target_check')
    def test_navigation(self):
        self.assertEqual(next_observation('navigation', True), 'fresh_state')
    def test_ambiguous(self):
        self.assertEqual(next_observation('stable', False), 'fresh_state')
    def test_visual(self):
        self.assertEqual(next_observation('visual', True), 'visual_check')
    def test_commit(self):
        self.assertEqual(next_observation('commit', True), 'approval_and_review')
    def test_uncertain_commit(self):
        self.assertEqual(next_observation('uncertain_commit', True), 'verify_no_retry')
    def test_blocked(self):
        self.assertEqual(next_observation('blocked', True), 'stop')
    def test_unknown(self):
        self.assertEqual(next_observation('unknown', True), 'stop')
    def test_simulated_counts(self):
        res=simulate([('stable',True),('stable',True),('navigation',True),('commit',True)])
        self.assertEqual(res['baseline_full_scan_count'],5)
        self.assertEqual(res['optimized_full_scan_count'],2)
        self.assertEqual(res['target_checks'],2)
        self.assertEqual(res['approval_reviews'],1)
if __name__=='__main__': unittest.main()
