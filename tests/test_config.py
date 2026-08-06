from pathlib import Path

from lowbit_skin_fusion.config import load_experiment_config


def test_load_experiment_config() -> None:
    config = load_experiment_config(Path("configs/int8_efficientnet_b0.yaml"))
    assert config.backbone == "efficientnet_b0"
    assert config.precision == "int8_fake_bottleneck"
    assert config.bottleneck_dim == 256
