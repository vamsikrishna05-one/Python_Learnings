import heapq


def maximizeDeploymentReliability(capacities, upgradeBudget, deploymentSize):
    if (
        not capacities
        or deploymentSize <= 0
        or deploymentSize > len(capacities)
    ):
        return 0

    answer = 0
    max_possible = max(capacities) + upgradeBudget // deploymentSize

    for bit in range(max_possible.bit_length(), -1, -1):
        target = answer | (1 << bit)
        costs = []
        already_suitable = 0

        for capacity in capacities:
            missing_bits = target & ~capacity

            if missing_bits == 0:
                already_suitable += 1
                if already_suitable == deploymentSize:
                    break
            else:
                highest_missing_bit = missing_bits.bit_length() - 1
                mask = (1 << (highest_missing_bit + 1)) - 1
                upgraded_capacity = (
                    (capacity & ~mask) | (target & mask)
                )
                costs.append(upgraded_capacity - capacity)

        if already_suitable >= deploymentSize:
            answer = target
            continue

        needed = deploymentSize - already_suitable

        if (
            len(costs) >= needed
            and sum(heapq.nsmallest(needed, costs)) <= upgradeBudget
        ):
            answer = target

    return answer


if __name__ == "__main__":
    capacities = [3, 1, 2]
    upgrade_budget = 3
    deployment_size = 2

    print(maximizeDeploymentReliability(
        capacities,
        upgrade_budget,
        deployment_size
    ))
