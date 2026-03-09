def plurality_voting(preferences, candidates):

    votes = {c: 0 for c in candidates}

    for pref in preferences:
        top_choice = pref[0]
        votes[top_choice] += 1

    winner = max(votes, key=votes.get)

    return winner, votes


def borda_count(preferences, candidates):

    scores = {c: 0 for c in candidates}
    n = len(candidates)

    for pref in preferences:
        for i, candidate in enumerate(pref):
            scores[candidate] += (n - i - 1)

    winner = max(scores, key=scores.get)

    return winner, scores


def approval_voting(preferences, candidates):

    approvals = {c: 0 for c in candidates}

    for pref in preferences:
        approved = pref[:2]

        for candidate in approved:
            approvals[candidate] += 1

    winner = max(approvals, key=approvals.get)

    return winner, approvals