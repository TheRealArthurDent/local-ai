# Common paths for the bench scripts. Override any of them in the environment.
#   BENCH_DIR    this bench/ folder (default: the parent of scripts/)
#   MODELS_DIR   where the GGUF/safetensors models live (mounted read-only into the containers)
#   ANSIBLE_DIR  infrastructure repo's ansible/ dir (inventory + ansible.cfg); its ../.venv has the playbook runner
#   POWER_METER  the Shelly MQTT reader (sub.py), POWER_PY the Python with paho-mqtt
BENCH_DIR=${BENCH_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}
MODELS_DIR=${MODELS_DIR:-$HOME/models}
ANSIBLE_DIR=${ANSIBLE_DIR:-$HOME/src/infrastructure/ansible}
ANSIBLE_PLAYBOOK=${ANSIBLE_PLAYBOOK:-$ANSIBLE_DIR/../.venv/bin/ansible-playbook}
POWER_METER=${POWER_METER:-$HOME/power-meter/sub.py}
POWER_PY=${POWER_PY:-$BENCH_DIR/.venv/bin/python}
RESULTS_DIR=${RESULTS_DIR:-$BENCH_DIR/results/runs}
INVENTORY_DIR=${INVENTORY_DIR:-$BENCH_DIR/results/inventory}
LOG_DIR=${LOG_DIR:-$BENCH_DIR/logs}
export BENCH_DIR MODELS_DIR ANSIBLE_DIR ANSIBLE_PLAYBOOK POWER_METER POWER_PY RESULTS_DIR INVENTORY_DIR LOG_DIR
mkdir -p "$RESULTS_DIR" "$LOG_DIR"
