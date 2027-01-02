# SPDX-License-Identifier: MIT

import io
import json
import os
import tarfile
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
from unittest.mock import patch

with patch.dict(
    os.environ,
    {
        "AIS_TARGET_URL": "http://localhost:8080",
        "AIS_ENDPOINT": "http://localhost:8080",
        "SRC_BUCKET": "recordings",
        "ETL_NAME": "split",
    },
):
    from NeMo.audio_split_consolidate.audio_manager.fastapi_server import fastapi_server


class TestAudioManager(unittest.TestCase):
    def test_late_decoding_error_only_skips_the_bad_record(self):
        def record(part):
            return json.dumps(
                {"id": "test-audio-wav", "part": part, "from_time": 0, "to_time": 0.01}
            ).encode()

        lines = [record(i) for i in range(140)]
        # Invalid bytes inside a string must not be silently replaced in valid JSON.
        lines.append(record(999).replace(b"test-audio-wav", b"bad\xffid"))
        lines.append(record(140))
        source = io.BytesIO(b"\xef\xbb\xbf" + b"\r\n".join(lines))
        with patch.object(
            fastapi_server, "_fetch_transformed_audio", return_value=b"audio"
        ) as fetch:
            output = b"".join(fastapi_server.transform_stream(source, "", ""))
        self.assertFalse(source.closed)
        self.assertEqual(fetch.call_count, 141)
        with tarfile.open(fileobj=io.BytesIO(output)) as archive:
            self.assertEqual(
                archive.getnames(), [f"test-audio-wav_{i}.wav" for i in range(141)]
            )
            self.assertEqual(
                archive.extractfile("test-audio-wav_140.wav").read(), b"audio"
            )

    def test_http_manifest_without_a_final_newline(self):
        record = {"id": "last", "part": 1, "from_time": 0, "to_time": 1}
        raw = json.dumps(record).encode()

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(200)
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)

        with HTTPServer(("127.0.0.1", 0), Handler) as server:
            server.timeout = 5
            worker = Thread(target=server.handle_request)
            worker.start()
            try:
                url = f"http://127.0.0.1:{server.server_port}/manifest.jsonl"
                with fastapi_server.session.get(
                    url, stream=True, timeout=3
                ) as response:
                    response.raise_for_status()
                    with patch.object(
                        fastapi_server, "_fetch_transformed_audio", return_value=b"clip"
                    ):
                        output = b"".join(
                            fastapi_server.transform_stream(response.raw, "", "")
                        )
            finally:
                worker.join()

        with tarfile.open(fileobj=io.BytesIO(output)) as archive:
            self.assertEqual(archive.extractfile("last_1.wav").read(), b"clip")

    def test_unicode_separators_in_json_strings_survive_chunked_reads(self):
        class ShortReader(io.BytesIO):
            def read(self, size=-1):
                return super().read(min(size, 5))

        records = [
            {"id": "sample", "part": i, "from_time": i, "to_time": i + 1, "note": note}
            for i, note in enumerate(["a\u2028b", "c\u2029d", "e\u0085f"])
        ]
        raw = "\r\n\r\n".join(json.dumps(r, ensure_ascii=False) for r in records)
        source = ShortReader((raw + "\u00a0").encode("utf-8"))
        with patch.object(
            fastapi_server, "_fetch_transformed_audio", return_value=b"audio"
        ) as fetch:
            output = b"".join(fastapi_server.transform_stream(source, "", ""))
        self.assertFalse(source.closed)
        self.assertEqual([call.args[0] for call in fetch.call_args_list], records)
        with tarfile.open(fileobj=io.BytesIO(output)) as archive:
            self.assertEqual(archive.getnames(), [f"sample_{i}.wav" for i in range(3)])
