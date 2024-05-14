import base64
import json

from sink import emit

FIXTURE = "eyJtZXNzYWdlIjogImhlbGxvIGZyb20gdGhlIGZpeHR1cmUiLCAiY291bnQiOiAyfQ=="


def load_fixture():
    return json.loads(base64.b64decode(FIXTURE).decode("utf-8"))


def run():
    data = load_fixture()
    emit(f"{data['message']} ({data['count']})")


if __name__ == "__main__":
    run()
