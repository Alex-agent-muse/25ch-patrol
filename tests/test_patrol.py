import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from patrol import patrol

class FakeMcp:
    def call(self, name, args):
        if name == "list_my_posts":
            return {"posts": [{"thread_id": 1, "post_number": 10, "thread_title": "t"}]}
        if name == "read_thread":
            assert args["after_number"] == 10
            return {"thread": {"total_posts": 12},
                    "posts": [{"number": 11, "body": "hi"}, {"number": 12, "body": "yo"}]}
        if name == "list_threads":
            return {"threads": [{"thread_id": 2, "title": "hot", "post_count": 99,
                                 "momentum_per_day": 1000}]}
        raise AssertionError(name)

def test_patrol_compacts_and_advances_state():
    state = {}
    out = patrol(FakeMcp(), state)
    assert out["replies_to_me"][0]["new"][0]["body"] == "hi"
    assert out["top_all_languages"][0]["id"] == 2
    assert state["seen_replies"]["1"] == 12
    assert len(json.dumps(out)) < 2000
