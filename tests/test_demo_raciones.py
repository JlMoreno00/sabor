"""Public example over stdio, without requiring the user's Sabor instance."""
import asyncio
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock, patch

from scripts import demo_raciones


class DemoTests(unittest.TestCase):
    def test_console_matches_names_to_factors_when_mcp_reverses_recipes(self):
        call = demo_raciones.llamar

        async def reversed_recipes(client, tool, **kwargs):
            result = await call(client, tool, **kwargs)
            if tool == "add_to_shopping_list" and result["ok"]:
                result["data"]["recipes"].reverse()
            return result

        output = StringIO()
        with (patch.object(demo_raciones, "llamar", reversed_recipes),
              patch.object(sys, "argv", ["demo_raciones.py"]), redirect_stdout(output)):
            demo_raciones.main()
        self.assertRegex(output.getvalue(), r"Pan con tomate +3 / 2 = 1,5\n +Gazpacho +3 / 4 = 0,75")

    def test_old_server_is_detected_before_writes(self):
        old = SimpleNamespace(name="add_to_shopping_list", inputSchema={"properties": {}})
        client = AsyncMock()
        client.list_tools.return_value = SimpleNamespace(tools=[old])
        with self.assertRaisesRegex(RuntimeError, "target_servings"):
            asyncio.run(demo_raciones.preparar_menu(client))
        client.call_tool.assert_not_called()

    def test_demo_runs_from_another_directory_and_ignores_external_config(self):
        script = Path(demo_raciones.__file__).resolve()
        from tempfile import TemporaryDirectory
        import os
        with TemporaryDirectory() as work:
            external = Path(work, 'untouched.db')
            result = subprocess.run(
                [sys.executable, str(script), "--json"], cwd=work, capture_output=True,
                text=True, timeout=60, check=True,
                env={**os.environ, "SABOR_CONFIG": str(Path(work, "not-found.toml")),
                     "SABOR_STORE_DB": str(external), "SABOR_STORE": "mealie",
                     "MEALIE_BASE_URL": "https://example.invalid"})
            self.assertFalse(external.exists())
        report = json.loads(result.stdout)
        self.assertEqual(report["lineas_tras_rechazo"], 0)
        self.assertEqual(report["factores"], {"pan-con-tomate": 1.5, "gazpacho": 0.75})
        self.assertCountEqual(report["lista"], ["180 g pan", "900 g tomate", "90 g pepino",
                                               "45 ml aceite de oliva"])
