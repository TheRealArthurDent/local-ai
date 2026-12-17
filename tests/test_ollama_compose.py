"""ollama/docker-compose.yaml and the ollama role fit together."""

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
COMPOSE = ROOT / "ollama" / "docker-compose.yaml"
ROLE = ROOT / "ansible" / "roles" / "ollama"


def compose():
    return yaml.safe_load(COMPOSE.read_text())


def service():
    return compose()["services"]["ollama"]


def defaults():
    return yaml.safe_load((ROLE / "defaults" / "main.yaml").read_text())


def test_image_is_pinned_from_docker_hub():
    """Renovate updates the version; Docker Hub publishes release dates for minimumReleaseAge."""
    assert re.fullmatch(r"ollama/ollama:\d+\.\d+\.\d+(@sha256:[0-9a-f]{64})?", service()["image"])


def test_gpu_comes_through_cdi():
    """infrastructure's nvidia_gpu role sets the GPU up for CDI, not for the legacy nvidia runtime."""
    assert "nvidia.com/gpu=all" in service()["devices"]
    assert "runtime" not in service()


def test_models_and_modelfiles_are_mounted_read_only_from_the_roles_directories():
    volumes = service()["volumes"]
    assert f"{defaults()['ollama_models_dir']}:/models:ro" in volumes
    assert f"{defaults()['ollama_modelfiles_dir']}:/modelfiles:ro" in volumes


def test_ollama_state_lives_in_a_named_volume():
    assert "ollama:/root/.ollama" in service()["volumes"]
    assert "ollama" in compose()["volumes"]


def test_the_model_stays_loaded():
    """Loading the model takes seconds; voice requests must not wait for it."""
    assert service()["environment"]["OLLAMA_KEEP_ALIVE"] == "-1"


def test_container_name_matches_the_role():
    """The role runs `ollama create` in the container by this name."""
    assert service()["container_name"] == defaults()["ollama_container_name"]


def test_compose_up_waits_for_a_healthy_container():
    assert service()["healthcheck"]["test"][:2] == ["CMD", "ollama"]


def test_every_model_file_is_pinned_and_checksummed():
    for model in defaults()["ollama_models"]:
        for file in model["files"]:
            assert re.fullmatch(r"[0-9a-f]{40}", file["revision"]), file
            assert re.fullmatch(r"[0-9a-f]{64}", file["sha256"]), file


def test_the_api_is_published_on_the_hosts_loopback_only():
    """Clients in the LAN go through infrastructure's reverse proxy; benchmarks on the host use localhost."""
    assert service()["ports"] == ["127.0.0.1:11434:11434"]


def test_the_published_port_has_a_network_that_is_not_internal():
    """siz is internal, and Docker publishes no ports of a container that is only in internal networks: the
    project's default network carries the loopback port."""
    assert "default" in service()["networks"]
    assert not compose()["networks"].get("default", {}).get("internal", False)


def test_the_reverse_proxy_reaches_ollama_in_the_network_siz():
    """infrastructure's nginx proxies https://ollama.<host> to ollama:11434 in siz, which its stack role creates."""
    assert "siz" in service()["networks"]
    assert compose()["networks"]["siz"] == {"external": True}
    assert service()["container_name"] == "ollama"
