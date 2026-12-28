import ast
import unittest

from preview import Example


class TestExample(unittest.TestCase):
    def test_runner_contract(self):
        self.assertEqual(Example.describe(), {'scrape_video': {'async': True, 'parameters': ['ids']}, 'scrape_comments': {'async': True, 'parameters': ['video_id', 'max_scrape_pages']}, 'scrape_channel': {'async': True, 'parameters': ['channel_ids']}, 'scrape_channel_videos': {'async': True, 'parameters': ['channel_id', 'sort_by', 'max_scrape_pages']}, 'scrape_search': {'async': True, 'parameters': ['search_query', 'max_scrape_pages', 'search_params']}, 'scrape_shorts': {'async': True, 'parameters': ['ids']}, 'scrape_transcript': {'async': True, 'parameters': ['video_ids']}})

    def test_missing_parameter(self):
        args = ast.parse("def fetch(url, *, language): pass").body[0].args
        call = ast.parse("fetch('sample')").body[0].value
        with self.assertRaises(TypeError):
            Example.bind(args, call)
    def test_async_contract(self):
        regular = ast.parse("def fetch(url): pass").body[0]
        coroutine = ast.parse("async def fetch(url): pass").body[0]
        self.assertNotEqual(Example.signature(regular), Example.signature(coroutine))
