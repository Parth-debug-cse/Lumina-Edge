import subprocess
from pathlib import Path


ROOT = Path(__file__).parents[2]


def test_start_api_rejects_a_backend_port_collision() -> None:
    result = subprocess.run(
        [
            str(ROOT / "start_api.sh"),
            "--model",
            "dummy.gguf",
            "--gpu",
            "vulkan",
            "--port",
            "19421",
            "--mlx-port",
            "19421",
        ],
        cwd=ROOT,
        capture_output=True,
        check=False,
        text=True,
        timeout=10,
    )

    assert result.returncode == 1
    assert "API gateway and backend ports must be different" in result.stderr
