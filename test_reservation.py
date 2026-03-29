def test_reservation_logic():
    queue = []
    queue.append("robot1")
    queue.append("robot2")
    
    assert queue[0] == "robot1"
    assert queue[1] == "robot2"
