import pytest
from qualityhub.spc import subgroup_statistics, xbar_r_limits, capability

def test_subgroup_statistics():
    s = subgroup_statistics([1,2,3,4,5,6], 3)
    assert list(s["mean"]) == [2.0, 5.0]
    assert list(s["range"]) == [2.0, 2.0]

def test_xbar_r_limits():
    s = subgroup_statistics([1,2,3,4,5,6], 3)
    limits = xbar_r_limits(s, 3)
    assert limits["xbar_cl"] == pytest.approx(3.5)
    assert limits["r_cl"] == pytest.approx(2.0)

def test_capability_positive():
    values = [9.8,10.0,10.1,9.9,10.2] * 5
    result = capability(values, 9.0, 11.0, 5)
    assert result["cp"] > 0
    assert result["cpk"] > 0

def test_rejects_bad_subgroup_length():
    with pytest.raises(ValueError):
        subgroup_statistics([1,2,3], 2)

def test_rejects_invalid_spec_limits():
    with pytest.raises(ValueError):
        capability([1,2,3,4], 5, 4, 2)
