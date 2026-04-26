import pytest
import datetime

@pytest.fixture(scope='session')
def qiqian():
    pass
    print('start time：',datetime.datetime.now())

    yield
    print('end time：',datetime.datetime.now())