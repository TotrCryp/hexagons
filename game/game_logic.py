import random


def get_dispute_winner(attacker, defender, attacker_score, defender_score):
    return random.choice(
        [attacker] * attacker_score + [defender] * defender_score
    )


def territorial_dispute(placement, attacker, defender, hexagon):
    attacker_score = 1
    defender_score = 0
    if hexagon.owner == defender:
        defender_score += 1

    neighbors_central_points = hexagon.get_neighbors_central_points()
    for cp in neighbors_central_points.values():
        neighbor_hex = placement.get(cp)
        if neighbor_hex:
            if neighbor_hex.owner == attacker:
                attacker_score += 1
            elif neighbor_hex.owner == defender:
                defender_score += 1

    print(f"Attacker score: {attacker_score}")
    print(f"Defender score: {defender_score}")
    winner = get_dispute_winner(attacker, defender, attacker_score, defender_score)
    print(f"Winner score: {winner.color.name}")
    return winner
