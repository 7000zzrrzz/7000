import pytest

def test_web():
    assert 1==1


def test_api():
    assert 1==2


def test_pass():
    assert 1==1


def test_fail():
    assert 1==2

@pytest.fixture
def f():
    assert 1==2

def test_error(f):
    pass

@pytest.mark.skip
def test_skip():
    pass


@pytest.mark.xfail
def test_xpass():
    pass


@pytest.mark.xfail
def test_xfail():
    assert 1==2
