from pathlib import Path
import sys
import unittest

from mcp import Client, StdioServerParameters

from mcp_server.server import PUBLIC_SKILLS, mcp


class PublicMcpServerTests(unittest.IsolatedAsyncioTestCase):
    async def test_stdio_server_starts(self) -> None:
        server = Path(__file__).resolve().parents[1] / "mcp_server" / "server.py"
        parameters = StdioServerParameters(command=sys.executable, args=[str(server)])
        async with Client(parameters, raise_exceptions=True) as client:
            result = await client.call_tool("list_skills", {})
            self.assertFalse(result.is_error)

    async def test_lists_only_public_skills(self) -> None:
        async with Client(mcp, raise_exceptions=True) as client:
            result = await client.call_tool("list_skills", {})
            self.assertFalse(result.is_error)
            skills = result.structured_content["result"]
            self.assertEqual([item["name"] for item in skills], list(PUBLIC_SKILLS))

    async def test_reads_public_skill(self) -> None:
        async with Client(mcp, raise_exceptions=True) as client:
            result = await client.call_tool(
                "get_skill", {"name": "anlogic-fpga-workflow"}
            )
            self.assertFalse(result.is_error)
            self.assertIn("Anlogic FPGA Workflow", result.structured_content["content"])

    async def test_lists_and_reads_public_attachment(self) -> None:
        async with Client(mcp, raise_exceptions=True) as client:
            listed = await client.call_tool(
                "list_skill_files", {"name": "anlogic-fpga-workflow"}
            )
            path = "references/stage-summary-template.md"
            self.assertIn(path, listed.structured_content["result"])

            read = await client.call_tool(
                "read_skill_file",
                {"name": "anlogic-fpga-workflow", "relative_path": path},
            )
            self.assertFalse(read.is_error)
            self.assertEqual(read.structured_content["path"], path)

    async def test_rejects_unknown_skill(self) -> None:
        async with Client(mcp, raise_exceptions=True) as client:
            result = await client.call_tool("get_skill", {"name": "private-skill"})
            self.assertTrue(result.is_error)

    async def test_rejects_path_traversal(self) -> None:
        async with Client(mcp, raise_exceptions=True) as client:
            result = await client.call_tool(
                "read_skill_file",
                {"name": "anlogic-fpga-workflow", "relative_path": "../README.md"},
            )
            self.assertTrue(result.is_error)


if __name__ == "__main__":
    unittest.main()
