import unittest

from stim_qpu import gottesman_knill, quantumlib_metadata


class StimAdapterTests(unittest.TestCase):
    def test_metadata_names_upstream_package(self) -> None:
        meta = quantumlib_metadata()
        self.assertEqual(meta["repository"], "Stim")
        self.assertEqual(meta["package"], "stim")
        self.assertIn("gottesman_knill", meta["algorithms"])

    def test_gottesman_knill_tableau_of_ten_qubits(self) -> None:
        r = gottesman_knill(10)
        self.assertEqual(r["qubits"], 10)
        self.assertEqual(r["stabilizerBits"], 10 * (2 * 10 + 1))
        self.assertEqual(r["tableauBits"], 2 * 10 * (2 * 10 + 1))
        self.assertEqual(r["amplitudes"], 2**10)
        self.assertLess(r["tableauBits"], r["amplitudes"])

    def test_gottesman_knill_ghz_stabilizers_and_outcomes(self) -> None:
        r = gottesman_knill(3, seed=5)
        self.assertEqual(sorted(r["stabilizers"]), ["+XXX", "+Z_Z", "+_ZZ"])
        self.assertEqual(len(set(r["measurements"])), 1)
        self.assertEqual(len(r["measurements"]), 3)

    def test_gottesman_knill_is_seeded(self) -> None:
        self.assertEqual(gottesman_knill(8, seed=11), gottesman_knill(8, seed=11))

    def test_rejects_bad_input(self) -> None:
        with self.assertRaises(ValueError):
            gottesman_knill(0)

    def test_no_network_client_remains(self) -> None:
        import importlib.util

        self.assertIsNone(importlib.util.find_spec("stim_qpu.mcp_client"))


if __name__ == "__main__":
    unittest.main()
