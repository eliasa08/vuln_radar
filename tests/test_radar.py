import unittest

import radar


class BuildTest(unittest.TestCase):
    def test_ranking(self):
        base = {"vendorProject": "V", "product": "P", "vulnerabilityName": "N",
                "dateAdded": "2026-01-01"}
        kev = [{**base, "cveID": "CVE-A"},
               {**base, "cveID": "CVE-B", "knownRansomwareCampaignUse": "Known"}]
        rows = radar.build(kev, {"CVE-A": 0.5, "CVE-B": 0.9})
        self.assertEqual([(r["cve"], r["score"]) for r in rows], [("CVE-B", 93), ("CVE-A", 35)])
