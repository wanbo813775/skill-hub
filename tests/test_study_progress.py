import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class StudyProgressTest(unittest.TestCase):
    def test_installed_skill_resumes_across_processes_and_isolates_projects(self):
        with tempfile.TemporaryDirectory() as tmp:
            workspace = Path(tmp)
            first = workspace / "first" / "demo"
            second = workspace / "second" / "demo"
            first.mkdir(parents=True)
            second.mkdir(parents=True)
            subprocess.run([str(ROOT / "scripts/skill"), "install", "study", "--target", "codex",
                            "--scope", "project", "--project-dir", str(first)], check=True,
                           capture_output=True)
            script = first / ".agents/skills/study/scripts/progress.py"

            def run(project, *args, ok=True):
                # 每次启动新进程，只把本机进度文件重定向到测试临时目录。
                cmd = ("import runpy, sys; from pathlib import Path; "
                       "from unittest.mock import patch; "
                       "home = Path(sys.argv.pop(1)); sys.argv.pop(0); "
                       "patch.object(Path, 'home', return_value=home).start(); "
                       "runpy.run_path(sys.argv[0], run_name='__main__')")
                result = subprocess.run([sys.executable, "-c", cmd, str(workspace), str(script),
                                         "--project", str(project), *args], capture_output=True, text=True)
                if ok:
                    self.assertEqual(result.returncode, 0, result.stderr)
                    return json.loads(result.stdout)
                self.assertNotEqual(result.returncode, 0)

            run(first, "--revision", "0", "outline", "注册", "查询")
            run(first, "--revision", "1", "route", "entry.py#register", "store.py#save")
            run(first, "--revision", "2", "advance", "entry.py#register")
            run(first, "--revision", "2", "advance", "entry.py#register", ok=False)
            resumed = run(first, "show")
            feature = resumed["features"][0]
            self.assertEqual(feature["chain"][feature["read"]], "store.py#save")
            self.assertEqual(run(first, "show"), resumed)
            self.assertEqual(run(second, "show")["features"], [])
            run(first, "--revision", "3", "advance", "store.py#save")
            next_feature = run(first, "--revision", "4", "route", "query.py#get")["features"][1]
            self.assertEqual(next_feature, {"name": "查询", "chain": ["query.py#get"], "read": 0})
