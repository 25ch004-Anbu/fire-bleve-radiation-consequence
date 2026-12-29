from fire_bleve.radiation import bleve_fireball


def test_bleve_thresholds_ordered():
    r = bleve_fireball(10_000.0)["thresholds_m"]
    assert r["r_37.5_kW_m2_m"] < r["r_12.5_kW_m2_m"] < r["r_4.0_kW_m2_m"]
