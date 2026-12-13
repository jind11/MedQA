import json
import unittest

import insert_text_to_elasticsearch as en
import insert_text_to_elasticsearch_zh as zh


class BulkPayloadTest(unittest.TestCase):
    def test_every_action_and_document_is_newline_terminated(self):
        for loader in (en, zh):
            for sentences in ([], ['one'], ['one', '中文']):
                with self.subTest(loader=loader.__name__, sentences=sentences):
                    payload = loader.sentences_to_elasticsearch_payload(sentences)
                    lines = payload.split('\n')
                    self.assertEqual(lines.pop(), '')
                    expected = []
                    for sentence in sentences:
                        expected.extend([{'index': {}}, {'body': sentence}])
                    self.assertEqual([json.loads(line) for line in lines], expected)
