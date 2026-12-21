from atlas.spider_sense.ml_baseline import detect_events
from atlas.spider_sense.sensors import SensorChannel


def test_sensor_z_score_empty() -> None:
    assert SensorChannel("test").z_score() == 0.0


def test_sensor_z_score_after_reads() -> None:
    channel = SensorChannel("test")
    for index in range(10):
        channel.read(1.0, float(index))
    channel.read(100.0, 10.0)
    assert abs(channel.z_score()) > 2


def test_detect_events() -> None:
    assert 5 in detect_events([0.0, 0.0, 0.0, 0.0, 0.0, 20.0, 0.0])
