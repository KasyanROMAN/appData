# app/tests/test_simple.py

from django.test import SimpleTestCase

# Простая функция для проверки
def hello_world():
    return "Hello, World!"

class HelloWorldTest(SimpleTestCase):

    def test_hello_world(self):
        result = hello_world()
        self.assertEqual(result, "Hello, World!")
