import pytest
import datetime

@pytest.fixture(scope='session')
def qiqian():

    print('用例的开始时间：',datetime.datetime.now())

    yield '我是七千'
    print('用例的结束时间：',datetime.datetime.now())