from budget import run
def test_summary():
    out=run("income a 1000\nexpense b 250\nprint summary")
    assert "Remaining: 750" in out and "75.0%" in out
def test_k_suffix_and_goals():
    out=run("income a 500k\nexpense b 100k\ngoal trip 800k\nprint goals")
    assert "2.0 months" in out
def test_error_line():
    try:
        run("income a 1\nbogus x"); assert False
    except SyntaxError as e: assert "line 2" in str(e)
if __name__=="__main__":
    test_summary(); test_k_suffix_and_goals(); test_error_line(); print("3/3 tests PASS")
