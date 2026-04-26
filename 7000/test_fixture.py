import datetime

import pytest


@pytest.mark.usefixtures('qiqian')
def test_v1():
   print('我是测试用例,我正在执行')

class TestUser:
    @pytest.fixture(scope='class')
    def qiqian(self):
      print('xxxx',datetime.datetime.now())
      yield 'i an qiqian'
      print('xxxx',datetime.datetime.now())

    def test_api(self,qiqian):
        print(qiqian)

    def test_web(self,qiqian):
        print(qiqian)

    def test_ut(self, qiqian):
        print(qiqian)



class TestGoods:

    def test_api(self,qiqian):
        print(qiqian)

    def test_web(self,qiqian):
        print(qiqian)

    def test_ut(self, qiqian):
        print(qiqian)