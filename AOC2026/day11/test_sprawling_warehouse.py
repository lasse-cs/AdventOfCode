from sprawling_warehouse import Instruction


def test_apply_instruction():
    assert (
        Instruction(amount=48, operation="+", conditional=("<", 460)).execute(2026)
        == 2026
    )
    assert Instruction(amount=1538, operation="-").execute(2026) == -488
    assert (
        Instruction(amount=4769, operation="-", conditional=("<", 2385)).execute(2385)
        == 2385
    )
    assert (
        Instruction(amount=4769, operation="-", conditional=("<", 2385)).execute(2384)
        == 2385
    )
